import threading

def run_background(target, *args):
    t = threading.Thread(target=target, args=args, daemon=True)
    t.start()
