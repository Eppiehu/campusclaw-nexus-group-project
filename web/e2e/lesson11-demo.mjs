import { chromium } from '@playwright/test';
import { mkdir } from 'node:fs/promises';

const output = '../demo-recording';
await mkdir(output, { recursive: true });
const browser = await chromium.launch();
try {
  const context = await browser.newContext({
    viewport: { width: 1280, height: 720 },
    recordVideo: { dir: output, size: { width: 1280, height: 720 } },
  });
  const page = await context.newPage();
  await page.goto('http://127.0.0.1:8089/login');
  await page.getByRole('heading', { name: '登录教学平台' }).waitFor();
  await page.waitForTimeout(3000);
  await page.locator('input#username, #username input').fill('student_a1');
  await page.locator('input#password, #password input').fill(process.env.NEXUS_STUDENT_PASSWORD);
  await page.getByRole('button', { name: '登录', exact: true }).click();
  await page.getByRole('heading', { name: '工作台' }).waitFor();
  await page.waitForTimeout(4000);
  await page.goto('http://127.0.0.1:8089/materials');
  await page.getByRole('button', { name: '光合作用课堂讲义' }).waitFor();
  if (await page.getByText('B 班实验讲义', { exact: true }).count()) {
    throw new Error('A 班看到了 B 班讲义');
  }
  await page.waitForTimeout(4500);
  await page.getByRole('button', { name: '光合作用课堂讲义' }).click();
  await page.locator('.material-body').getByText('植物利用光能', { exact: false }).waitFor();
  await page.waitForTimeout(7000);
  await context.close();
  await page.video().saveAs(output + '/lesson11-browser.webm');
  console.log('PASS 登录、A 班讲义列表、B 班材料隔离、讲义正文');
} finally {
  await browser.close();
}
