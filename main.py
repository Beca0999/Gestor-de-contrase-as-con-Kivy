from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from models import registrar_usuario, verificar_usuario, obtener_contraseñas, agregar_contraseña, eliminar_contraseña
from kivy.uix.button import Button
import pyperclip
from kivy.lang import Builder

class LoginScreen(Screen): pass
class MainScreen(Screen): pass

class GestorApp(App):
    def build(self):
        Builder.load_file("gestor.kv")
        return self.root
    
    def registrar_usuario(self, username, password):
        status = self.root.get_screen('login').ids.status_label
        exito, mensaje = registrar_usuario(username, password)
        status.text = mensaje

    def iniciar_sesion(self, username, password):
        status = self.root.get_screen('login').ids.status_label
        valido, user_id = verificar_usuario(username, password)
        if valido:
            self.usuario_id = user_id
            self.root.current = 'main'
            self.mostrar_contraseñas()
            status.text = ''
        else:
            status.text = 'Credenciales inválidas'

    def copiar_portapapeles(self, contraseña):
        pyperclip.copy(contraseña)
        print("Contraseña copiada")

    def mostrar_contraseñas(self):
        contenedor = self.root.get_screen('main').ids.lista_contrasenas
        contenedor.clear_widgets()
        contraseñas = obtener_contraseñas(self.usuario_id)
        for cid, servicio, usuario, pwd in contraseñas:
            btn = Button(text=f'{servicio} | {usuario} | {pwd}', size_hint_y=None, height=40)
            btn.bind(on_press=lambda x, c=cid: self.eliminar(c))
            contenedor.add_widget(btn)

    def agregar_contraseña(self, servicio, usuario_servicio, contraseña):
        agregar_contraseña(self.usuario_id, servicio, usuario_servicio, contraseña)
        self.mostrar_contraseñas()

    def eliminar(self, id_contraseña):
        eliminar_contraseña(id_contraseña)
        self.mostrar_contraseñas()

if __name__ == '__main__':
    GestorApp().run()
