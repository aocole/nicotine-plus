# SPDX-FileCopyrightText: 2025 Nicotine+ Contributors
# SPDX-License-Identifier: GPL-3.0-or-later

"""
Example Plugin: Tab Creation

This plugin demonstrates how to add a custom tab to the main window in Nicotine+.

To use this plugin:
1. The plugin is enabled by including "tab_example" in the enabled plugins list
2. When the plugin loads, create_main_tab() is called
3. The tab is displayed in the main window and can be reordered like other tabs
4. When the plugin is disabled, destroy_main_tab() is called for cleanup
"""

import html

from gi.repository import Gtk

from pynicotine.pluginsystem import BasePlugin


class Plugin(BasePlugin):

    def __init__(self):

        super().__init__()

        # Optional: Add plugin settings
        self.settings = {
            "tab_label": "My Tab"
        }
        self.metasettings = {
            "tab_label": {
                "description": "Tab label:",
                "type": "string"
            }
        }

        # Store reference to the tab for cleanup
        self._tab_page = None
        self._content_box = None
        self._toolbar = None
        self._toolbar_start_content = None
        self._toolbar_end_content = None

    def init(self):
        """Called after settings have loaded."""
        pass

    def create_main_tab(self):
        """
        Create a tab for the main window.

        This method is called automatically after the plugin is loaded.
        Override this method to create and return a tab.

        Returns:
            A dictionary with tab information, or None if no tab should be created.
            Required keys:
                - 'tab_id': unique identifier (string)
                - 'tab_label': display name (string)
                - 'tab_page': GTK widget containing the tab content
            Optional keys:
                - 'tab_icon': icon name (string, e.g. 'document-properties-symbolic')
        """

        # Create the main page container
        page = Gtk.Box()

        # Create a scrollable content area
        scrolled = Gtk.ScrolledWindow()
        scrolled.set_vexpand(True)
        scrolled.set_hexpand(True)

        # Create content box (will be cleared and refilled on tab focus)
        content_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
        content_box.set_margin_top(12)
        content_box.set_margin_bottom(12)
        content_box.set_margin_start(12)
        content_box.set_margin_end(12)

        scrolled.set_child(content_box)
        page.append(scrolled)

        # Create toolbar
        toolbar = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=0)

        # Create toolbar start content (usually title/search)
        toolbar_start_content = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        toolbar_start_label = Gtk.Label()
        toolbar_start_label.set_markup("<b>Example Tab</b>")
        toolbar_start_content.append(toolbar_start_label)

        # Create toolbar end content (usually buttons)
        toolbar_end_content = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)

        hello_button = Gtk.Button(label="Say Hello")
        hello_button.connect("clicked", lambda w: self.log("Hello from the toolbar!"))
        toolbar_end_content.append(hello_button)

        world_button = Gtk.Button(label="Say World")
        world_button.connect("clicked", lambda w: self.log("World from the toolbar!"))
        toolbar_end_content.append(world_button)

        # Pack toolbar content
        toolbar.append(toolbar_start_content)
        toolbar_start_content.set_hexpand(False)

        toolbar.append(toolbar_end_content)
        toolbar_end_content.set_hexpand(True)

        # Store references
        self._tab_page = page
        self._content_box = content_box
        self._toolbar = toolbar
        self._toolbar_start_content = toolbar_start_content
        self._toolbar_end_content = toolbar_end_content

        # Return tab information with focus callback and toolbar
        return {
            'tab_id': 'tab_example',
            'tab_label': 'Example Tab',
            'tab_page': page,
            'tab_icon': 'application-x-addon-symbolic',
            'tab_focus_callback': self._on_tab_focus,
            'toolbar': toolbar,
            'toolbar_start_content': toolbar_start_content,
            'toolbar_end_content': toolbar_end_content
        }

    def _on_tab_focus(self, *_args):
        """Called when the tab is activated/focused."""
        if self._content_box is None:
            return

        # Clear previous content
        while (child := self._content_box.get_first_child()) is not None:
            self._content_box.remove(child)

        # Add "Hello World" message
        hello_label = Gtk.Label()
        hello_label.set_markup("<big><b>Hello World!</b></big>")
        hello_label.set_margin_top(24)
        self._content_box.append(hello_label)

        # Add some content
        description = Gtk.Label()
        description.set_wrap(True)
        description.set_text(
            "This is an example of a custom tab added by a plugin.\n\n"
            "This message appears when you click on the tab.\n\n"
            "You can add any GTK widgets here to create your custom interface.\n\n"
            "This tab can be reordered and its position will be saved."
        )
        description.set_margin_top(12)
        self._content_box.append(description)

        # Add a separator
        separator = Gtk.Separator(orientation=Gtk.Orientation.HORIZONTAL)
        separator.set_margin_top(12)
        self._content_box.append(separator)

        # Add some interactive elements
        button_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        button_box.set_halign(Gtk.Align.CENTER)
        button_box.set_margin_top(12)

        button1 = Gtk.Button(label="Button 1")
        button1.connect("clicked", lambda w: self.log("Button 1 clicked"))
        button_box.append(button1)

        button2 = Gtk.Button(label="Button 2")
        button2.connect("clicked", lambda w: self.log("Button 2 clicked"))
        button_box.append(button2)

        self._content_box.append(button_box)

    def destroy_main_tab(self):
        """
        Clean up when the tab is being destroyed.

        This method is called automatically when the plugin is disabled.
        Override this method to clean up resources used by your tab.
        """
        self._tab_page = None
        self._content_box = None
        self._toolbar = None
        self._toolbar_start_content = None
        self._toolbar_end_content = None

    def disable(self):
        """Called when the plugin is being disabled."""
        pass

    def unloaded_notification(self):
        """Called after the plugin has been fully unloaded."""
        pass
