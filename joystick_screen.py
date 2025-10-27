from kivy.animation import Animation
from kivy.uix.screenmanager import Screen
from kivy.core.window import Window
from kivy.clock import Clock

from pidev.kivy.ImageButton import ImageButton
from pidev.Joystick import Joystick

import os.path

import pygame

try:
    joy = Joystick(0, False)
except pygame.error as e:
    print("No joystick connected, please connect and try again.")


class JoystickScreen(Screen):

    cat_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Cat.png")

    def on_enter(self):
        # TODO: Schedule joy_update to run every 0.05 seconds - DONE
        print("Call to on_enter from JoystickScreen")
        self.x = 0.5
        self.y = 0.5
        self.fake_x = 0
        self.fake_y = 0
        self.update = Clock.schedule_interval(self.joy_update, 0.05)

    def on_leave(self):
        # TODO: Unschedule joy_update so it stops running - DONE
        print("Call to on_leave from JoystickScreen")
        self.ids.cat.size_hint = (0.2, 0.2)
        self.update.cancel()

    def joy_update(self, dt=None):
        # TODO: Find the Joystick source code in your pidev folder or below
        #  Joystick source code: https://github.com/dpengineering/RaspberryPiCommon/blob/master/pidev/Joystick.py
        # TODO: Get joystick x and y values - DONE
        # TODO: Update x and y labels with joystick values - DONE
        # TODO: Move ImageButton based on joystick input - DONE
        # TODO: Call update_buttons_clicked() - DONE
        print("Call to joy_update from JoystickScreen")
        self.a_good_number = 100
        self.x = self.x + joy.get_axis("x")/self.a_good_number
        self.y = self.y + -joy.get_axis("y")/self.a_good_number
        self.fake_x = self.fake_x + joy.get_axis("x")
        self.fake_y = self.fake_y + -joy.get_axis("y")
        self.ids.x_status.text = "x: " + str(round(self.fake_x, 3))
        self.ids.y_status.text = "y: " + str(round(self.fake_y, 3))
        self.update_buttons_clicked()

    def update_buttons_clicked(self):
        # TODO: Find which buttons are pressed (0–9) - DONE
        print("Call to check_buttons_clicked from JoystickScreen")
        self.buttons = ""
        for i in range(9):
            if joy.get_button_state(i):
                self.buttons = self.buttons + str(i + 1) + ", "
        if self.buttons == "":
            self.ids.button_status.text = "No buttons pressed"
        else:
            self.ids.button_status.text = self.buttons[:-2]

        # TODO: Update corresponding label - DONE
        #       (show pressed numbers or 'No Buttons Pressed')

    def switch_screen_main(self):
        # TODO: Animate the ImageButton before switching back to main screen - DONE
        print("Call to switch_screen_main from JoystickScreen")
        anim = Animation(size_hint = (1, 1), duration = 2, t = "in_bounce")
        anim.start(self.ids.cat)

        Clock.schedule_once(self.set_current_manager_main, 2)

    def set_current_manager_main(self, dt=None):
        self.manager.current = "main"

