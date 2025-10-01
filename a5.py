# Vatsa Gupta
# vatsag@uci.edu
# 88321416

'''
Main function that implements the GUI of the direct
messaging chat
'''

import json
import tkinter as tk
from tkinter import ttk, filedialog
import tkinter.simpledialog
from ds_messenger import DirectMessenger
import ds_client
from Profile import Profile


class Body(tk.Frame):
    '''
    Initialized a body class that implements important
    functions in the body of GUI like select recipient, insert
    messages in message and entry editor etc
    '''
    def __init__(self, root, recipient_selected_callback=None):
        '''
        Initialized the class with attributes
        '''
        tk.Frame.__init__(self, root)
        self.root = root
        self._contacts = [str]
        self._select_callback = recipient_selected_callback
        self._draw()

    def node_select(self, event):
        '''
        Used to select a recipient when clicked
        '''
        index = int(self.posts_tree.selection()[0])
        entry = self._contacts[index]
        if self._select_callback is not None:
            self._select_callback(entry)

    def insert_contact(self, contact: str):
        '''
        Adds the people you sent messages to in a list
        '''
        self._contacts.append(contact)
        id = len(self._contacts) - 1
        self._insert_contact_tree(id, contact)

    def _insert_contact_tree(self, id, contact: str):
        '''
        If a contact is too big, it truncates it to the first
        24 characters
        '''
        if len(contact) > 25:
            entry = contact[:24] + "..."
        id = self.posts_tree.insert('', id, id, text=contact)

    def insert_user_message(self, message: str):
        '''
        Inserts a user message to the screen
        '''
        self.entry_editor.insert(tk.END, message + '\n', 'entry-right')

    def insert_contact_message(self, message: str):
        '''
        Inserts a new contact to the screen
        '''
        self.entry_editor.insert(1.0, message + '\n', 'entry-left')

    def get_text_entry(self) -> str:
        '''
        Retrieves the text that the user is writing to send
        '''
        return self.message_editor.get('1.0', 'end').rstrip()

    def set_text_entry(self, text: str):
        '''
        Deletes current text on screen and inserts
        new text
        '''
        self.message_editor.delete(1.0, tk.END)
        self.message_editor.insert(1.0, text)

    def _draw(self):
        '''
        Finally designs the basic layout of the class.
        '''
        posts_frame = tk.Frame(master=self, width=250)
        posts_frame.pack(fill=tk.BOTH, side=tk.LEFT)

        self.posts_tree = ttk.Treeview(posts_frame)
        self.posts_tree.bind("<<TreeviewSelect>>", self.node_select)
        self.posts_tree.pack(fill=tk.BOTH, side=tk.TOP,
                             expand=True, padx=5, pady=5)

        entry_frame = tk.Frame(master=self, bg="")
        entry_frame.pack(fill=tk.BOTH, side=tk.TOP, expand=True)

        editor_frame = tk.Frame(master=entry_frame, bg="red")
        editor_frame.pack(fill=tk.BOTH, side=tk.LEFT, expand=True)

        scroll_frame = tk.Frame(master=entry_frame, bg="blue", width=10)
        scroll_frame.pack(fill=tk.BOTH, side=tk.LEFT, expand=False)

        message_frame = tk.Frame(master=self, bg="yellow")
        message_frame.pack(fill=tk.BOTH, side=tk.TOP, expand=False)

        self.message_editor = tk.Text(message_frame, width=0, height=5)
        self.message_editor.pack(fill=tk.BOTH, side=tk.LEFT,
                                 expand=True, padx=0, pady=0)

        self.entry_editor = tk.Text(editor_frame, width=0, height=5)
        self.entry_editor.tag_configure('entry-right', justify='right')
        self.entry_editor.tag_configure('entry-left', justify='left')
        self.entry_editor.pack(fill=tk.BOTH, side=tk.LEFT,
                               expand=True, padx=0, pady=0)

        entry_editor_scrollbar = tk.Scrollbar(master=scroll_frame,
                                              command=self.entry_editor.yview)
        self.entry_editor['yscrollcommand'] = entry_editor_scrollbar.set
        entry_editor_scrollbar.pack(fill=tk.Y, side=tk.LEFT,
                                    expand=False, padx=0, pady=0)


class Footer(tk.Frame):
    '''
    Initialized a footer class that implements important
    functions in the footer of GUI like publish button,
    send button etc.
    '''
    def __init__(self, root, send_callback=None, publish_callback=None):
        '''
        Initialized the class with attributes
        '''
        tk.Frame.__init__(self, root)
        self.root = root
        self._send_callback = send_callback
        self._publish_callback = publish_callback
        self._draw()

    def send_click(self):
        '''
        Executes when user presses send
        '''
        if self._send_callback is not None:
            self._send_callback()

    def publish_click(self):
        '''
        Executes when user presses publish
        '''
        if self._publish_callback is not None:
            self._publish_callback()

    def _draw(self):
        '''
        Finally draws the main layout of the class.
        '''
        save_button = tk.Button(master=self, text="Send",
                                width=20, command=self.send_click)
        save_button.pack(fill=tk.BOTH, side=tk.RIGHT,
                         padx=5, pady=5)
        publish_button = tk.Button(master=self, text="Publish",
                                   width=20, command=self.publish_click)
        publish_button.pack(fill=tk.BOTH, side=tk.LEFT,
                            padx=5, pady=5)
        self.footer_label = tk.Label(master=self, text="Ready.")
        self.footer_label.pack(fill=tk.BOTH, side=tk.LEFT, padx=5)


class NewContactDialog(tk.simpledialog.Dialog):
    '''
    Initialized a newcontact class that sets the server, username, and
    password.
    '''
    def __init__(self, root, title=None, user=None, pwd=None, server=None):
        '''
        Initialized the class with attributes
        '''
        self.root = root
        self.server = server
        self.user = user
        self.pwd = pwd
        super().__init__(root, title)

    def body(self, frame):
        '''
        Creates entries for username, password, and server
        '''
        self.server_label = tk.Label(frame, width=30, text="DS Server Address")
        self.server_label.pack()
        self.server_entry = tk.Entry(frame, width=30)
        self.server_entry.insert(0, self.server)
        self.server_entry.pack()

        self.username_label = tk.Label(frame, width=30, text="Username")
        self.username_label.pack()
        self.username_entry = tk.Entry(frame, width=30)
        self.username_entry.insert(0, self.user)
        self.username_entry.pack()
        self.password_label = tk.Label(frame, width=30, text="Password")
        self.password_label.pack()
        self.password_entry = tk.Entry(frame, width=30, show='*')
        self.password_entry.insert(0, self.pwd)
        self.password_entry.pack()

    def apply(self):
        '''
        retrieves the values of username, password
        and server
        '''
        self.user = self.username_entry.get()
        self.pwd = self.password_entry.get()
        self.server = self.server_entry.get()


class MainApp(tk.Frame):
    '''
    Initialized a mainapp class that finally executes all thd commands
    (send, receive, select recipient) etc.
    '''
    def __init__(self, root):
        '''
        Initialized the class with attributes
        '''
        tk.Frame.__init__(self, root)
        self.root = root
        self.username = 'VatsaG'
        self.password = 'h19'
        self.server = '168.235.86.101'
        self.recipient = None
        self.direct_messenger = DirectMessenger(self.server,
                                                self.username, self.password)
        self.message = ''
        self._draw()
        self.check_new()
        self.add_autom()

    def send_message(self):
        '''
        sends the message to the selected user and
        adds their data to a file
        '''
        x = self.body.get_text_entry()
        self.body.set_text_entry(x)
        self.message = x
        self.publish(self.message)
        pr = Profile()
        pr.load_profile("storage.dsu")
        pr.add_message("sent", self.recipient, self.message)
        pr.add_friends(self.recipient)
        pr.save_profile("storage.dsu")
        self.direct_messenger.send(self.message, self.recipient)
        self.body.message_editor.delete(1.0, tk.END)

    def add_contact(self):
        '''
        adds a contact when user wants to add
        '''
        userinp = tkinter.simpledialog.askstring("Contact", "Add a friend")
        self.body.insert_contact(userinp)

    def add_autom(self):
        '''
        automatically adds the stored friends in
        the GUI
        '''
        with open("storage.dsu", "r") as r:
            L = r.readlines()
            for i in L:
                k = json.loads(i)
            friends = k['friends']
            for j in friends:
                self.body.insert_contact(j)

    def recipient_selected(self, recipient):
        '''
        selects a recipient and sends him a message
        whenever he/she presses send
        '''
        self.recipient = recipient
        self.body.entry_editor.delete(1.0, tk.END)
        with open("storage.dsu", "r") as r:
            L = r.readlines()
            for i in L:
                k = json.loads(i)
            msg = k['messages']
            for j in msg:
                if str(j[1]) == self.recipient:
                    if j[0] == 'sent':
                        self.body.entry_editor.insert(
                            tk.END, j[2] + '\n', 'entry-right')
                    elif j[0] == 'received':
                        self.body.entry_editor.insert(
                            tk.END, j[2] + '\n', 'entry-left')

    def configure_server(self):
        '''
        allows the user to change the login info
        '''
        ud = NewContactDialog(self.root, "Configure Account",
                              self.username, self.password, self.server)
        ud.body(tk.Frame(self.root))
        ud.apply()
        self.root = ud.root
        self.username = ud.user
        self.password = ud.pwd
        self.server = ud.server
        self.direct_messenger = DirectMessenger(ud.server, ud.user, ud.pwd)
        pr = Profile(ud.server, ud.user, ud.pwd)
        with open("storage.dsu", "w") as data:
            pr.save_profile(data.name)

    def publish(self, message: str):
        '''
        used to insert the sent message on the screen
        '''
        self.body.insert_user_message(self.message)

    def pub(self):
        '''
        used to publish the message online on
        server
        '''
        x = self.body.get_text_entry()
        self.body.set_text_entry(x)
        self.message = x
        ds_client.send(self.server, 3021, self.username, self.password, x)
        self.body.message_editor.delete(1.0, tk.END)

    def check_new(self):
        '''
        Checks for new messages and stores the
        essage and recipient in the file
        '''
        pr = Profile()
        try:
            pr.load_profile("storage.dsu")
        except Exception as e:
            pr = Profile(self.server, self.username, self.password)
            with open("storage.dsu", "w") as data:
                pr.save_profile(data.name)
        L = self.direct_messenger.retrieve_new()
        for i in L:
            pr.add_friends(i.recipient)
            pr.add_message("received", i.recipient, i.message)
            if i.recipient == self.recipient:
                self.body.entry_editor.insert(
                    tk.END, i.message + '\n', 'entry-left')
        pr.save_profile("storage.dsu")
        self.root.after(2000, self.check_new)

    def _draw(self):
        '''
        draws the main layout of the class
        '''
        menu_bar = tk.Menu(self.root)
        self.root['menu'] = menu_bar
        menu_file = tk.Menu(menu_bar)
        menu_bar.add_cascade(menu=menu_file, label='File')
        menu_file.add_command(label='New')
        menu_file.add_command(label='Open...')
        menu_file.add_command(label='Close')

        settings_file = tk.Menu(menu_bar)
        menu_bar.add_cascade(menu=settings_file, label='Settings')
        settings_file.add_command(label='Add Contact',
                                  command=self.add_contact)
        settings_file.add_command(label='Configure DS Server',
                                  command=self.configure_server)
        self.body = Body(self.root,
                         recipient_selected_callback=self.recipient_selected)
        self.body.pack(fill=tk.BOTH, side=tk.TOP, expand=True)
        self.footer = Footer(self.root,
                             send_callback=self.send_message,
                             publish_callback=self.pub)
        self.footer.pack(fill=tk.BOTH, side=tk.BOTTOM)


if __name__ == "__main__":
    main = tk.Tk()

    main.title("ICS 32 Distributed Social Messenger")

    main.geometry("720x480")

    main.option_add('*tearOff', False)
    app = MainApp(main)
    main.update()
    main.minsize(main.winfo_width(), main.winfo_height())
    main.mainloop()
