import octoprint.plugin
import tempfile
import flask
import requests
import os
from octoprint.access.permissions import Permissions

class OctoHaLightPlugin(octoprint.plugin.StartupPlugin,
                       octoprint.plugin.TemplatePlugin,
                       octoprint.plugin.SettingsPlugin,
                       octoprint.plugin.AssetPlugin,
                       octoprint.plugin.SimpleApiPlugin):

    def __init__(self):
        self.token = ""
        self.base_url = ""
        self.light_id = ""
        self.ca_pem = tempfile.NamedTemporaryFile()

    def on_after_startup(self):
        self.token = self._settings.get(["token"])
        self.base_url = self._settings.get(["base_url"])
        self.light_id = self._settings.get(["light_id"])
        self.ca_pem.write(self._settings.get(["ca_pem"]).encode("utf-8"))
        self.ca_pem.seek(0)

    def on_api_command(self, command, data):
        if command == "state":
            return self.get_state()
        if not Permissions.CONTROL.can():
            return flask.make_response("Insufficient rights", 403)

        self.toggle()
        return flask.make_response("OK", 200)

    def toggle(self):
        r = None
        if os.path.getsize(self.ca_pem.name) != 0:
            r = requests.post(self.base_url + "/api/services/light/toggle", headers={
                          "Authorization": "Bearer " + self.token,
                          "Content-Type": "application/json"
                      },
                      json={"entity_id": self.light_id},
                      verify=self.ca_pem.name)
        else:
            r = requests.post(self.base_url + "/api/services/light/toggle", headers={
                          "Authorization": "Bearer " + self.token,
                          "Content-Type": "application/json"
                      },
                      json={"entity_id": self.light_id})
        if r.status_code != 200:
            self._logger.error(r.status_code)

    def get_state(self):
        verify_arg = True
        if os.path.getsize(self.ca_pem.name) != 0:
            verify_arg = self.ca_pem.name
        r = requests.get(f"{self.base_url}/api/states/{self.light_id}",
                         headers={"Authorization": f"Bearer {self.token}",
                         "Content-Type": "application/json"
                     },
                     verify=verify_arg
                    )

        if r.status_code != 200:
            self._logger.error(r.status_code)
            return flask.make_response("Cant get state", 500)



        return flask.jsonify({"state": r.json()["state"]})




    def get_api_commands(self):
        return dict(
            toggle=[],
            state=[]
        )


    def get_assets(self):
     return dict(
         js=["js/octohalight.js"],
         css=["css/webfont.css"]
     )

    def get_template_configs(self):
        return [
            dict(type="settings", custom_bindings=False)
        ]

    def on_settings_save(self, data):
        octoprint.plugin.SettingsPlugin.on_settings_save(self, data)
        self.token = self._settings.get(["token"])
        self.base_url = self._settings.get(["base_url"])
        self.light_id = self._settings.get(["light_id"])
        self.ca_pem.write(self._settings.get(["ca_pem"]).encode("utf-8"))
        self.ca_pem.seek(0)

    def get_settings_defaults(self):
        return dict(
            token="",
            base_url="",
            light_id="",
            ca_pem=""
        )

    def on_shutdown(self):
        os.remove(self.ca_pem.name)




__plugin_pythoncompat__ = ">=3.10,<4"
__plugin_implementation__ = OctoHaLightPlugin()
