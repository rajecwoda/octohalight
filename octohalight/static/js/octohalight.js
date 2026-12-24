$(function() {
    function OctoHaLightViewModel(parameters) {
        var self = this;

        self.pollTimer = null;
        self.settings = parameters[0];




        self.click = function () {
<<<<<<< HEAD
            clearTimeout(self.pollTimer);
=======
>>>>>>> 384a2da1a2135699d059181f967fc05daec3a500
            self.state(
                self.state() === "nf nf-md-lightbulb"
                  ? "nf nf-md-lightbulb_outline"
                  : "nf nf-md-lightbulb"
              );
            $.ajax({
                url: API_BASEURL + "plugin/octohalight",
                type: "POST",
                dataType: "json",
                data: JSON.stringify({
                    command: "toggle"
                }),
                contentType: "application/json; charset=UTF-8",
<<<<<<< HEAD
                complete: function (data, status) {
                    self.pollTimer = setTimeout(self.poll, 5000);
=======
                success: function (data, status) {
                    self.updateState();
>>>>>>> 384a2da1a2135699d059181f967fc05daec3a500
                }
            });
        };

        self.state = ko.observable("nf nf-md-lightbulb_outline");

        self.poll = function() {
<<<<<<< HEAD
            clearTimeout(self.pollTimer);
            self.updateState();
            self.pollTimer = setTimeout(self.poll, 5000);
=======
            self.updateState();
            setTimeout(self.poll, 5000);
>>>>>>> 384a2da1a2135699d059181f967fc05daec3a500
        };

        this.updateState = function () {
            $.ajax({
                url: API_BASEURL + "plugin/octohalight",
                type: "POST",
                dataType: "json",
                data: JSON.stringify({
                    command: "state"
                }),
                contentType: "application/json; charset=UTF-8",
                success: function (data, status) {
                    if(status == "success") {
                        if(data.state == "on") {
                            self.state("nf nf-md-lightbulb");
                        }
                        else {
                            self.state("nf nf-md-lightbulb_outline");
                        }
                    }
                }
            });
        };

        self.poll();
    }

    // This is how our plugin registers itself with the application, by adding some configuration
    // information to the global variable OCTOPRINT_VIEWMODELS
    OCTOPRINT_VIEWMODELS.push([
        // This is the constructor to call for instantiating the plugin
        OctoHaLightViewModel,

        // This is a list of dependencies to inject into the plugin, the order which you request
        // here is the order in which the dependencies will be injected into your view model upon
        // instantiation via the parameters argument
        ["settingsViewModel"],

        // Finally, this is the list of selectors for all elements we want this view model to be bound to.
        ["#navbar_plugin_octohalight"]
    ]);
});
