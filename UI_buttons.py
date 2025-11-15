import SignInPage
import RegisterPage

def onClickGBB(windowtohide,windowtoshow):
    windowtohide.hide()
    windowtoshow.show()

def onSignInClick(window, SignInWindow):
    print("DEBUG: onSignInClick called")
    window.hide()

    SignInWindow.show()

def onRegisterClick(window, RegisterWindow):
    window.hide()
    RegisterWindow.show()
    print("Step one: Clicked Register Button")