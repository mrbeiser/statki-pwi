class Scene:
    def __init__(self, manager):
        self.manager = manager
        self.notify = manager.notification

    def handle_event(self, event): pass
    def update(self, dt): pass
    def draw(self, screen): pass
