Feature: generaing game board

    Scenario: initiating game
        Given i am a player and want to start a game
            When i initiate the game command
            Then i should see three options