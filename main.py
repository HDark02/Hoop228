from kivymd.app import MDApp
from kivy.lang import Builder
from kivy.core.window import Window
from kivymd.uix.screenmanager import ScreenManager
from kivymd.uix.floatlayout import MDFloatLayout
from kivymd.uix.label import MDLabel, MDIcon
from kivy.properties import StringProperty, NumericProperty, ObjectProperty
from kivymd.uix.dialog import MDDialog
import webbrowser
import json
from datetime import datetime
import os
from kivy.core.audio_output import SoundLoader
from kivymd.toast.kivytoast.kivytoast import toast
Window.keyboard_anim_args ={'d': .2, 't': 'in_out_expo'}
Window.softinput_mode = "below_target"


class Dialog_pup(MDFloatLayout):
    pass
class Carte_apropos(MDFloatLayout):
    date= StringProperty()
    score= StringProperty()

class HoopScore(MDApp):
    dialog=None
    def on_start(self):
        try:
            self.load_histo()
        except:
            pass
        try:
            welcome_sound = SoundLoader.load("song/welcome_song.mp3")
            welcome_sound.play()
        except:
            print("\a")  # Bip console
    
    def build(self):
        self.icon = "image/icon.png"
        global screen_manager
        screen_manager = ScreenManager()
        for screen_ in  ["compter", "parametre", "propos", "result", "about_us"]:
            screen_manager.add_widget(Builder.load_file(f"{screen_}.kv"))

        return screen_manager
    def save_histo(self, score_and_date):
        if os.path.exists("histo.json"):
            with open("histo.json", "r") as file:
                game=json.load(file)

            game["games"].append(score_and_date)
            with open("histo.json", "w") as file:
                json.dump(game, file, indent= 4)
    def load_histo(self):
        off_from_screen = screen_manager.get_screen("acceuil").navig.historique_nav.histo_screen
        
        grid = screen_manager.get_screen("acceuil").navig.historique_nav.histo_screen.histo_place
   
        if os.path.exists("histo.json"):
            with open("histo.json", "r") as file:
                histo=json.load(file)
                if len(histo["games"]) > 0:
                    off_from_screen.aucun_match.opacity = 0
                    off_from_screen.aucun_match_1.opacity = 0
                    off_from_screen.aucun_match_2.opacity = 0
                    for games in histo["games"]:
                        date_game, game_score = games.split(",")
                        grid.size_hint_y += 0.125
                        grid.rows += 1
                        grid.add_widget(
                            Carte_apropos(date= date_game, score = game_score)
                        )
    def switch_screen(self, screen_name):
        screen_manager.get_screen("acceuil").navig.switch_tab(screen_name)
    def reinitialiser(self):
        renis=screen_manager.get_screen("acceuil").navig.score_nav.score_screen.plein_screen.screen_smale
        renis.score_equipe_a.text = "0"
        renis.score_equipe_b.text = "0"

    def add_score(self, color_in, score_):
        score_screen = screen_manager.get_screen("acceuil").navig.score_nav.score_screen.plein_screen.screen_smale
        self.play_score_sound()
        if color_in=="blue":
            score_screen.score_equipe_a.text = str(int(score_) + int(score_screen.score_equipe_a.text))
        else:
            score_screen.score_equipe_b.text = str(int(score_) + int(score_screen.score_equipe_b.text))
    def add_popup(self):
        if not self.dialog:
            self.dialog = MDDialog(
                title="Set backup account",
                size_hint=(.9, 0.5),
                radius=[20, 20, 20, 20],
                type="simple")
        self.dialog.add_widget(Dialog_pup())
            
        self.dialog.open()
    def resultat(self):
        score_screen = screen_manager.get_screen("acceuil").navig.score_nav.score_screen.plein_screen.screen_smale
        equipe_A = score_screen.score_equipe_a.text
        equipe_B = score_screen.score_equipe_b.text
        result_screen = screen_manager.get_screen("result").plein_screen.screen_smale
        result_screen.score_equipe_a.text = equipe_A
        result_screen.score_equipe_b.text = equipe_B
        screen_manager.transition.direction = "up"
        screen_manager.current = "result"
        date_score = datetime.now().strftime('%d/%m/%Y') + f" - {datetime.now().strftime('%H:%M')}" 
        off_from_screen = screen_manager.get_screen("acceuil").navig.historique_nav.histo_screen
        off_from_screen.aucun_match.opacity = 0
        off_from_screen.aucun_match_1.opacity = 0
        off_from_screen.aucun_match_2.opacity = 0
        grid = screen_manager.get_screen("acceuil").navig.historique_nav.histo_screen.histo_place
        grid.size_hint_y += 0.125
        grid.rows += 1
        grid.add_widget(
            Carte_apropos(date= date_score, score = equipe_A + " - " + equipe_B)
        )
        self.save_histo(date_score + "," + equipe_A + " - " + equipe_B)
        self.reinitialiser()
    def close(self):
        self.dialog.dismiss()
    def about_us(self):
        screen_manager.transition.direction = "left"
        screen_manager.current = "about_us"
    def go_back(self):
        screen_manager.transition.direction = "right"
        screen_manager.current = "acceuil"
    def contact_us(self, index):
        webbrowser.open(index)
    def play_score_sound(self):
        try:
            score_sound = SoundLoader.load("song/score_song.mp3")
            score_sound.play()
        except:
            print("\a")  # Bip console
    #########################
if __name__=="__main__":
    HoopScore().run()
