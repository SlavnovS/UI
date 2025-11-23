import time
from playwright.sync_api import Page, expect
from random import randint
import pytest


def test_text_box(page: Page):
    page.goto('https://demoqa.com/text-box')

    page.locator('#userName').fill('testQa')
    page.fill('#userEmail', 'test@qa.com')
    page.type('#currentAddress', 'Phuket, Thalang 99', delay=200)
    page.fill('#permanentAddress', 'Moscow, Mashkova 1')
    page.click('button#submit')

    expect(page.locator('#output #name')).to_have_text('Name:testQa')
    expect(page.locator('#output #email')).to_have_text('Email:test@qa.com')
    expect(page.locator('#output #currentAddress')).to_have_text('Current Address :Phuket, Thalang 99')
    expect(page.locator('#output #permanentAddress')).to_have_text('Permananet Address :Moscow, Mashkova 1')

    time.sleep(2)

def test_cinescope_registration(page):
    page.goto('https://dev-cinescope.coconutqa.ru/register')

    user_email = f'test_{randint(1, 9999)}@email.qa'

    page.fill("[name='fullName']", 'Жмышенко Валерий Альбертович')
    page.fill("[name='email']", user_email)
    page.type("[name='password']", 'qwerty123Q', delay=100)
    page.type("[name='passwordRepeat']", 'qwerty123Q', delay=100)
    page.get_by_role("button", name="Зарегистрироваться").click()
    page.wait_for_url('https://dev-cinescope.coconutqa.ru/login')
    expect(page.get_by_text("Подтвердите свою почту")).to_be_visible(visible=True, timeout=5000)

    time.sleep(2)

@pytest.mark.flaky(reruns=2, reruns_delay=5)
def test_web_tables(page):
    # page.pause()
    page.goto('https://demoqa.com/webtables', timeout=40000)

    page.get_by_role("button", name = "add").click()
    expect(page.locator('[class="modal-content"]')).to_be_visible()
    expect(page.get_by_text('Registration Form')).to_be_visible()
    expect(page.locator('[class="modal-body"]')).to_be_visible()

    page.fill('#firstName', 'Sanek')
    page.get_by_placeholder('last name').fill('Sanechek')
    page.fill('#userEmail', 'SanekSanechek@mail.com')
    page.get_by_placeholder('age').type('29', delay=200)
    page.type('#salary', '0')
    page.type('#department-wrapper [class="col-md-6 col-sm-6"] #department', '12')

    page.click('#submit')

    table = page.locator('.web-tables-wrapper')
    expect(table).to_contain_text('Sanek')
    expect(table).to_contain_text("Sanechek")
    expect(table).to_contain_text("SanekSanechek@mail.com")
    expect(table).to_contain_text("29")
    expect(table).to_contain_text("0")

def test_tools(page):
    page.goto('https://demoqa.com/checkbox', referer='https://google.com')

    page.get_by_role("button", name="Toggle").click(timeout=3000)
    page.get_by_role("button", name="Toggle").nth(2).click(timeout=3000)
    page.get_by_role("button", name="Toggle").nth(4).click(timeout=3000)

    page.locator('.rct-checkbox').nth(6).click()
    page.locator('.rct-checkbox').nth(7).click()

    expect(page.locator(".rct-icon.rct-icon-check").nth(0)).to_be_visible()
    expect(page.locator(".rct-icon.rct-icon-check").nth(1)).to_be_visible()
    expect(page.locator('#result')).to_contain_text("privateclassified")

    time.sleep(2)

    page.goto('https://demoqa.com/radio-button', referer='https://google.com')

    page.locator('label', has_text="Impressive").click()
    expect(page.locator('.mt-3')).to_contain_text("Impressive")

    time.sleep(2)

def test_active(page):
    page.goto('https://demoqa.com/radio-button')
    print('')
    print(f"Кнопка Yes активна?: {(page.locator('label', has_text='yes')).is_enabled()}")
    print(f"Кнопка Impressive активна?: {(page.locator('label', has_text='impressive')).is_enabled()}")
    print(f"Кнопка No не активна?: {not (page.locator('label', has_text='no')).is_enabled()}")
    expect(page.locator('label', has_text='yes')).to_be_enabled()
    expect(page.locator('label', has_text='impressive')).to_be_enabled()
    expect(page.locator('label', has_text='no')).not_to_be_enabled()

    page.locator('label', has_text="Impressive").click()
    expect(page.locator('label', has_text="Impressive")).to_be_checked()  # проверяем, что отмечен


    page.goto('https://demoqa.com/checkbox')
    print(f"Раздел Home виден?: {(page.locator('.rct-text').nth(0)).is_visible()}")
    print(f"Раздел Desktop не виден?: {not (page.locator('.rct-text').nth(1)).is_visible()}")
    page.get_by_role('button', name="Toggle").click()
    print(f"Раздел Desktop виден?: {(page.locator('.rct-text').nth(1)).is_visible()}")

    print(f"Раздел WorkSpace не виден?: {not (page.locator('.rct-text').nth(4)).is_visible()}")
    page.get_by_role("button", name="Toggle").nth(2).click(timeout=3000)
    print(f"Раздел WorkSpace виден?: {(page.locator('.rct-text').nth(4)).is_visible()}")

    page.goto('https://demoqa.com/dynamic-properties')
    a = time.time()
    print(f"Элемент не виден?: {not page.is_visible('#visibleAfter')}")
    print(f"Элемент не активен?: {not page.is_enabled('#enableAfter')}")
    page.wait_for_selector('#visibleAfter', timeout=10000)
    print(f"Элемент виден?: {page.is_visible('#visibleAfter')}")
    print(f"Элемент активен?: {page.is_enabled('#enableAfter')}")
    b = time.time()
    print(f"Время тестирования: {b - a}")