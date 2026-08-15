import numpy as np
from manim import *

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9
config.frame_height = 16
config.background_color = BLACK


class IndianFlag(Scene):
    def construct(self):
        SAFFRON = "#FF9933"
        GREEN = "#138808"
        NAVY = "#000080"

        flag_width = 6.8
        flag_height = 4.5
        stripe_height = flag_height / 3

        flag_center = UP * 2.4
        left_x = flag_center[0] - flag_width / 2
        right_x = flag_center[0] + flag_width / 2

        points = 90

        wind_speed = 2.8
        main_amplitude = 0.30
        secondary_amplitude = 0.075
        horizontal_amplitude = 0.035
        phase = 0.0

        def wave_at_x(x, current_phase):
            d = np.clip((x - left_x) / flag_width, 0.0, 1.0)
            strength = d ** 1.15

            vertical = main_amplitude * strength * np.sin(2 * PI * d - current_phase)
            vertical += secondary_amplitude * strength * np.sin(4 * PI * d - current_phase * 1.55 + 0.5)
            horizontal = horizontal_amplitude * strength * np.sin(2 * PI * d - current_phase + PI / 2)

            return np.array([horizontal, vertical, 0])

        def create_stripe(center_y, color):
            x_values = np.linspace(left_x, right_x, points)
            top_points = [np.array([x, center_y + stripe_height / 2, 0]) for x in x_values]
            bottom_points = [np.array([x, center_y - stripe_height / 2, 0]) for x in reversed(x_values)]
            all_points = top_points + bottom_points + [top_points[0]]

            stripe = VMobject()
            stripe.set_points_as_corners(all_points)
            stripe.set_fill(color, opacity=1)
            stripe.set_stroke(width=0, opacity=0)
            return stripe

        saffron_y = flag_center[1] + stripe_height
        white_y = flag_center[1]
        green_y = flag_center[1] - stripe_height

        saffron = create_stripe(saffron_y, SAFFRON)
        white = create_stripe(white_y, WHITE)
        green = create_stripe(green_y, GREEN)

        cloth = VGroup(saffron, white, green)

        chakra_radius = 0.58
        chakra_center = np.array([flag_center[0], flag_center[1], 0])

        chakra = Circle(radius=chakra_radius, color=NAVY, stroke_width=6)
        chakra.move_to(chakra_center)

        hub = Dot(point=chakra_center, radius=0.065, color=NAVY)

        spokes = VGroup()
        for i in range(24):
            angle = i * TAU / 24
            endpoint = chakra_center + chakra_radius * np.array([np.cos(angle), np.sin(angle), 0])
            spokes.add(Line(chakra_center, endpoint, color=NAVY, stroke_width=2.5))

        chakra_group = VGroup(chakra, spokes, hub)

        pole_x = left_x - 0.22
        pole = Line(
            np.array([pole_x, -5.2, 0]),
            np.array([pole_x, 5.4, 0]),
            color="#555555",
            stroke_width=8,
        )
        pole_top = Circle(radius=0.10, color="#AAAAAA", fill_color="#AAAAAA", fill_opacity=1)
        pole_top.move_to(pole.get_end())

        pole_base = Line(
            np.array([pole_x - 0.45, -5.2, 0]),
            np.array([pole_x + 0.45, -5.2, 0]),
            color="#555555",
            stroke_width=10,
        )

        title = Text("HAPPY INDEPENDENCE DAY", font_size=43, weight=BOLD, color=WHITE)
        title.scale_to_fit_width(7.4)
        title.move_to(DOWN * 1.15)

        subtitle = Text("JAI HIND", font_size=34, weight=BOLD, color=WHITE)
        subtitle.next_to(title, DOWN, buff=0.28)

        left_line = Line(LEFT * 1.1, LEFT * 0.25, color=WHITE, stroke_width=4)
        right_line = Line(RIGHT * 0.25, RIGHT * 1.1, color=WHITE, stroke_width=4)
        decorative = VGroup(left_line, right_line).next_to(subtitle, DOWN, buff=0.35)

        self.play(
            GrowFromPoint(pole, np.array([pole_x, -5.2, 0])),
            run_time=1.2,
            rate_func=smooth,
        )
        self.play(
            FadeIn(pole_top, scale=0.5),
            FadeIn(pole_base),
            run_time=0.4,
        )

        self.play(GrowFromEdge(saffron, LEFT), run_time=1.0, rate_func=smooth)
        self.play(GrowFromEdge(white, LEFT), run_time=1.0, rate_func=smooth)
        self.play(GrowFromEdge(green, LEFT), run_time=1.0, rate_func=smooth)

        self.play(
            Create(chakra),
            Create(spokes),
            FadeIn(hub),
            run_time=1.2,
            rate_func=smooth,
        )
        self.play(
            Rotate(chakra_group, angle=TAU / 12, about_point=chakra_center),
            run_time=0.6,
            rate_func=smooth,
        )

        chakra_base = chakra_group.copy()

        wind_system = VGroup(cloth, chakra_group)

        self.remove(saffron, white, green, chakra, spokes, hub, chakra_group, cloth)
        self.add(wind_system)

        def update_wind(_mob, dt):
            nonlocal phase
            phase += dt * wind_speed
            x_values = np.linspace(left_x, right_x, points)

            for stripe, center_y in [(saffron, saffron_y), (white, white_y), (green, green_y)]:
                top_pts = [
                    np.array([x, center_y + stripe_height / 2, 0]) + wave_at_x(x, phase)
                    for x in x_values
                ]
                bot_pts = [
                    np.array([x, center_y - stripe_height / 2, 0]) + wave_at_x(x, phase)
                    for x in reversed(x_values)
                ]
                stripe.set_points_as_corners(top_pts + bot_pts + [top_pts[0]])

            chakra_disp = wave_at_x(flag_center[0], phase)
            chakra_group.become(chakra_base.copy().shift(chakra_disp))

        wind_system.add_updater(update_wind)

        self.play(
            FadeIn(title, shift=UP * 0.3),
            run_time=0.8,
        )
        self.play(
            FadeIn(subtitle, shift=UP * 0.2),
            Create(decorative),
            run_time=0.8,
        )

        self.wait(10)