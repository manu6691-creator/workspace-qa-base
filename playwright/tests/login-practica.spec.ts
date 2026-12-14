import { test, expect } from '@playwright/test';

const LOGIN_URL = 'https://practicetestautomation.com/practice-test-login/';

test.describe('REQ-LOGIN-001 · Login (sitio de práctica)', () => {
  test('TC-LOGIN-001 · login válido accede al área privada', async ({ page }) => {
    await page.goto(LOGIN_URL);
    await page.locator('#username').fill('student');
    await page.locator('#password').fill('Password123');
    await page.locator('#submit').click();
    await expect(page).toHaveURL(/logged-in-successfully/);
    await expect(page.getByRole('heading', { name: 'Logged In Successfully' })).toBeVisible();
  });

  test('TC-LOGIN-002 · usuario inválido muestra error', async ({ page }) => {
    await page.goto(LOGIN_URL);
    await page.locator('#username').fill('incorrectUser');
    await page.locator('#password').fill('Password123');
    await page.locator('#submit').click();
    await expect(page.locator('#error')).toHaveText('Your username is invalid!');
  });

  test('TC-LOGIN-003 · contraseña inválida muestra error', async ({ page }) => {
    await page.goto(LOGIN_URL);
    await page.locator('#username').fill('student');
    await page.locator('#password').fill('incorrectPassword');
    await page.locator('#submit').click();
    await expect(page.locator('#error')).toHaveText('Your password is invalid!');
  });
});
