import esharp_gui
import esharp_ai

# Initialisation
gui = esharp_gui.gui
ai = esharp_ai.ai

# Fonction de rappel pour le bouton
def on_click():
    print("Bouton cliqué !")
    prediction = ai.predict("hello")
    print("AI dit: " + prediction)

# Création de l'interface
win = gui.createWindow("E# Master App", 500, 400)
gui.addLabel(win, "Bienvenue dans le futur avec E#")
gui.addButton(win, "Cliquez-moi", on_click)

# Lancement
print("Démarrage de l'application GUI...")
gui.run()
