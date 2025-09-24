from behave import *

@given('we have behave installed')
def step_impl(context):
    pass

@when('we implement a test')
def step_impl(context):
    assert True is not False

@then('behave will test it for us!')
def step_impl(context):
    assert context.failed is False

@given('i am a player and want to start a game')
def step_impl(context):
    game_user = User('Steve')

@when('i initiate the game command')
def step_impl(context):
    assert 1 == 0

@then('i should see three options')
def step_impl(context):
    assert 1 == 0