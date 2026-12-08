*** Settings ***
Documentation       Smoke test for the successful Practice Test Automation login flow.
Resource            ../resources/login_page.resource
Suite Teardown      Close All Browsers
Test Tags           smoke    login    regression

*** Test Cases ***
Valid User Can Log In Successfully
    [Documentation]    Confirms valid credentials reach the successful login page.
    Open Login Page
    Enter Username    ${VALID_LOGIN}[username]
    Enter Password    ${VALID_LOGIN}[password]
    Submit Login Form
    Verify Successful Login URL
    Verify Successful Login Message
    Verify Logout Control Is Visible
