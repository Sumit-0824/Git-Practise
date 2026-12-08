*** Settings ***
Library     SeleniumLibrary
Variables   variables.py

*** Variables ***
${USERNAME_FIELD}       id=username
${PASSWORD_FIELD}       id=password
${SUBMIT_BUTTON}        id=submit
${LOGOUT_CONTROL}       xpath=//*[self::a or self::button][normalize-space(.)='Log out']

*** Keywords ***
Open Login Page
    Open Browser    ${LOGIN_URL}    Chrome    options=${CHROME_OPTIONS}
    Set Selenium Timeout    10 seconds
    Wait Until Element Is Visible    ${USERNAME_FIELD}
    Wait Until Element Is Visible    ${PASSWORD_FIELD}

Enter Username
    [Arguments]    ${username}
    Input Text    ${USERNAME_FIELD}    ${username}

Enter Password
    [Arguments]    ${password}
    Input Password    ${PASSWORD_FIELD}    ${password}

Submit Login Form
    Click Button    ${SUBMIT_BUTTON}

Verify Successful Login URL
    Wait Until Location Contains    practicetestautomation.com/logged-in-successfully/

Verify Successful Login Message
    Page Should Contain    Congratulations

Verify Logout Control Is Visible
    Wait Until Element Is Visible    ${LOGOUT_CONTROL}
