*** Settings ***
Library    SeleniumLibrary

*** Variables ***
${URL}     https://www.google.com
${BROWSER}     chrome
${SEARCH_TEXT}    Robot Framework

*** Test Cases ***
Open Google And Search
    Open Browser    ${URL}    ${BROWSER}
    Input Text      name=q    ${SEARCH_TEXT}
    Press Keys      name=q    ENTER
    Page Should Contain    Robot Framework
    Close Browser
