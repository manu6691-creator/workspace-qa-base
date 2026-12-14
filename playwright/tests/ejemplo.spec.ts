import { test, expect } from '@playwright/test';

// Ejemplo autocontenido: no necesita servidor. Adaptalo a tu app cuando la tengas.
test('TC-001: el navegador renderiza HTML', async ({ page }) => {
  await page.setContent('<h1>Hola QA</h1>');
  await expect(page.getByRole('heading', { name: 'Hola QA' })).toBeVisible();
});
