from manim import * 
import numpy as np

# Precomputations 
def precompute_lorenz( 
        initial_state, 
        sigma=10.0, 
        rho=28.0,
        beta=8/3, 
        dt=0.005, 
        steps=18000,
): 
    traj = np.zeros((steps, 3))
    state = np.array(initial_state, dtype=float).reshape(3,)

    def f(s): 
        x, y, z = s
        return np.array( 
            [
                sigma * (y - x),
                x * (rho - z) - y, 
                x * y - beta * z
            ], 
            dtype=float
        )
    
    for i in range(steps): 
        traj[i] = state

        k1 = f(state)
        k2 = f(state + 0.5 * dt * k1)
        k3 = f(state + 0.5 * dt * k2)
        k4 = f(state + dt * k3)

        state = state + (dt / 6) * (k1 + 2*k2 + 2*k3 + k4)

    return traj


# Actual Scene 
class LorenzAttractor(ThreeDScene): 
    def construct(self):
        # Axes 
        axes = ThreeDAxes( 
            x_range=(-30, 30, 10), 
            y_range=(-30, 30, 10), 
            z_range=(0, 65, 10),
            x_length=12, 
            y_length=12, 
            z_length=12,
        )
        axes.shift(DOWN * 0.5)

        self.set_camera_orientation(phi=70 * DEGREES, theta=45 * DEGREES, zoom=0.45)
        self.play(Create(axes), run_time=2.0)
        self.wait(0.2)

        # Shared prefix (one path starts off)
        prefix_steps = 3000 
        full_traj = precompute_lorenz([1.0, 1.0, 1.0])
        shared_prefix = full_traj[:prefix_steps]

        # Multiple branching trajectories
        NUM_BRANCHES = 16
        BRANCH_PERTURB = 1e-5 
        DECIMATION = 3
        TRAIL_LENGTH = 600
        pps = ValueTracker(60.0)

        COLORS = color_gradient( 
            [BLUE_E, BLUE_D, BLUE, BLUE_B, BLUE_A, PURPLE_B, PURPLE_A, PINK, LIGHT_PINK], 
            NUM_BRANCHES
        )

        trajectories = []

        for i in range (NUM_BRANCHES): 
            perturbed_state = shared_prefix[-1] + np.random.normal( 
                scale=BRANCH_PERTURB, size=3
            )

            branch = precompute_lorenz( 
                perturbed_state, 
                steps=12000
            )

            traj = np.vstack([shared_prefix, branch])[::DECIMATION]

            color = COLORS[i]

            # Dot and path 

            glow = Dot3D( 
                point=axes.c2p(*traj[0]), 
                radius=0.12, 
                color=color, 
                fill_opacity=0.25
            )
            dot = Dot3D( 
                point=axes.c2p(*traj[0]), 
                radius=0.05, 
                color=color, 
            )

            path = VMobject(color=color, stroke_width=2)
            path.start_new_path(dot.get_center())

            self.add(path, glow, dot)

            trajectories.append({
                "dot": dot, 
                "glow": glow,
                "path": path, 
                "traj": traj, 
                "index": 0.0
            })

        # Updaters 
        def make_updater(data): 
            def updater(mob, dt): 
                idx = data["index"]
                traj = data["traj"]

                if idx >= len(traj) - 2: 
                    return 
                
                i0 = int(idx)
                frac = idx - i0

                # Linear interpolation between samples for smooth motion 
                p = (1 - frac) * traj[i0] + frac * traj[i0 + 1]

                point = axes.c2p(*p)
                mob.move_to(point)

                data["path"].add_points_as_corners(np.array([point]))

                pts = data["path"].get_points()
                if len(pts) > TRAIL_LENGTH: 
                    data["path"].set_points(pts[-TRAIL_LENGTH:])

                # Advance by (points/sec)*dt
                data["index"] = idx + pps.get_value() * dt 

            return updater 
        
        for data in trajectories: 
            data["dot"].add_updater(make_updater(data))
        
        # Camera 
        self.begin_ambient_camera_rotation(rate=0.1)

        # Run animation 
        self.wait(70)

        self.stop_ambient_camera_rotation()
        self.begin_ambient_camera_rotation(rate=0.03)

        self.play(pps.animate.set_value(10.0), run_time=8, rate_func=smooth)
        self.play(pps.animate.set_value(2.0), run_time=6, rate_func=smooth)

        self.play(pps.animate.set_value(0.0), run_time=2, rate_func=smooth)
        self.stop_ambient_camera_rotation()

        self.wait(0.5)

        still_paths = []
        anims = []



        for data in trajectories: 
            k = int(data["index"])
            start = max(0, k - 6000)

            still_pts = [axes.c2p(*data["traj"][j]) for j in range(start, k, 1)]
            still_path = VMobject(color=data["path"].get_color(), stroke_width=2.5)

            if len(still_pts) < 2: 
                continue 

            still_path.set_points_as_corners(still_pts)
            still_path.set_shade_in_3d(True)

            # start invisible 
            still_path.set_stroke(opacity=0.0)
            self.add(still_path)
            still_paths.append(still_path)
            
            anims.append(data["path"].animate.set_stroke(opacity=0.0))
            anims.append(still_path.animate.set_stroke(opacity=0.9))

            data["dot"].animate.set_opacity(0.0)
            data["glow"].animate.set_opacity(0.0)

        self.play(*anims, run_time=1.5, rate_func=smooth)

        for data in trajectories: 
            data["path"].set_opacity(0.0)

        title = Text("Lorenz Attractor", font_size=48, color=WHITE)

        eqs = MathTex( 
            r"\dot{x}=\sigma(y-x)", 
            r"\dot{y}=x(\rho-z)-y", 
            r"\dot{z}=xy-\beta z",
            color=WHITE
        ).arrange(DOWN, aligned_edge=LEFT).scale(0.9)

        # Position title and equations at bottom 
        title.to_edge(DOWN).shift(UP * 2.0)
        eqs.next_to(title, DOWN, buff=0.35)

        panel = BackgroundRectangle(VGroup(title, eqs), buff=0.3, fill_opacity=0.35, fill_color=BLACK)
        panel.set_stroke(opacity=0.0)

        self.add_fixed_in_frame_mobjects(panel, title, eqs)

        panel.set_opacity(0)
        title.set_opacity(0)
        eqs.set_opacity(0)

        self.add(panel, title, eqs)

        self.play(
            panel.animate.set_opacity(0.35), 
            title.animate.set_opacity(1), 
            run_time=1.5
        )

        self.play(
            eqs.animate.set_opacity(1),
            run_time=2
        )
        self.wait(4)