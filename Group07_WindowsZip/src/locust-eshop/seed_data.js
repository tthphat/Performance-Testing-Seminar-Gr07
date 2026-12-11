// Script nạp dữ liệu kiểm thử vào SQLite cho EShop (Nhóm 07)
// Lưu ý: Khởi động `node server.js` trước (vì database.js tự reset bảng khi bật server),
// sau đó chạy `node seed_data.js --profile D1` (không tắt/bật lại server).
//
// Các mức dữ liệu (Profiles):
//   D0 : 1,000 users |     0 sản phẩm thêm (tổng     5) |     0 đơn hàng
//   D1 : 1,500 users | 1,000 sản phẩm thêm (tổng 1,005) |   500 đơn hàng
//   D2 : 1,500 users | 3,000 sản phẩm thêm (tổng 3,005) | 2,000 đơn hàng
//   D3 : 2,000 users | 5,000 sản phẩm thêm (tổng 5,005) | 5,000 đơn hàng
const path = require('path');
const fs = require('fs');

const repoRoot = path.resolve(__dirname, '..');
const sqlite3 = require(path.join(repoRoot, 'eshop-sut/backend/node_modules/sqlite3')).verbose();

const PROFILES = {
  D0: { users: 1000, products: 0, orders: 0 },
  D1: { users: 1500, products: 1000, orders: 500 },
  D2: { users: 1500, products: 3000, orders: 2000 },
  D3: { users: 2000, products: 5000, orders: 5000 },
};

const args = process.argv.slice(2);

function stringArg(flag, fallback) {
  const index = args.indexOf(flag);
  if (index === -1) return fallback;
  const raw = args[index + 1];
  if (!raw || raw.startsWith('--')) throw new Error(`${flag} requires a value`);
  return raw;
}

function countArg(flag, fallback, min, limit) {
  const index = args.indexOf(flag);
  if (index === -1) return fallback;
  const raw = args[index + 1];
  if (raw === undefined || !/^\d+$/.test(raw) || +raw < min || +raw > limit) {
    throw new Error(`${flag} must be an integer from ${min} to ${limit}`);
  }
  return Number(raw);
}

const profileName = stringArg('--profile', 'D1').toUpperCase();
const preset = PROFILES[profileName];
if (!preset) {
  throw new Error(`Unknown --profile "${profileName}". Valid: ${Object.keys(PROFILES).join(', ')}`);
}

const users = countArg('--users', preset.users, 1, 20000);
const products = countArg('--products', preset.products, 0, 50000);
const orders = countArg('--orders', preset.orders, 0, 100000);

const dbPath = path.join(repoRoot, 'eshop-sut/backend/database.sqlite');
const csvPath = path.resolve(__dirname, 'users.csv');
const keywordsCsvPath = path.resolve(__dirname, 'keywords.csv');

if (!fs.existsSync(dbPath)) {
  throw new Error('Database missing. Start EShop backend (`node server.js`) first.');
}

const db = new sqlite3.Database(dbPath);
db.configure('busyTimeout', 15000);

const run = (sql, params = []) =>
  new Promise((resolve, reject) =>
    db.run(sql, params, function (err) { err ? reject(err) : resolve(this); }),
  );
const all = (sql, params = []) =>
  new Promise((resolve, reject) =>
    db.all(sql, params, (err, rows) => (err ? reject(err) : resolve(rows))),
  );
const get = (sql, params = []) =>
  new Promise((resolve, reject) =>
    db.get(sql, params, (err, row) => (err ? reject(err) : resolve(row))),
  );
const runStmt = (stmt, params) =>
  new Promise((resolve, reject) =>
    stmt.run(params, function (err) { err ? reject(err) : resolve(this); }),
  );
const finalizeStmt = (stmt) =>
  new Promise((resolve, reject) => stmt.finalize((err) => (err ? reject(err) : resolve())));

const BRANDS = ['Apple', 'Samsung', 'Xiaomi', 'Sony', 'ASUS', 'Keychron', 'Logitech', 'Anker', 'Baseus', 'Dell'];
const TAGS = ['Pro', 'Ultra', 'Max', 'Air', 'Lite', 'Studio', 'Gaming', 'Wireless', 'Mini', 'Plus'];

function buildDescription(i) {
  const brand = BRANDS[i % BRANDS.length];
  const tag = TAGS[(i >> 2) % TAGS.length];
  return (
    `Synthetic EShop catalog item #${i} (${brand} ${tag}) for local performance & stress testing. ` +
    `Includes realistic payload length to exercise SQLite full-table scans and Node.js JSON serialization ` +
    `under high concurrency without pagination.`
  );
}

function writeKeywordsCsv(productCount) {
  const rows = [
    'tier,keyword,weight',
    'empty,,30',
  ];
  if (productCount > 0) {
    rows.push('broad,Product 0,15');
    rows.push('broad,Stress,10');
    const maxBlock = Math.max(1, Math.floor(productCount / 100));
    const sampleCount = Math.min(20, maxBlock);
    for (let s = 0; s < sampleCount; s++) {
      const block = Math.max(1, Math.round(((s + 0.5) * maxBlock) / sampleCount));
      const prefix = String(block).padStart(3, '0');
      rows.push(`medium,Product ${prefix},2`);
    }
  } else {
    rows.push('broad,Pro,20');
    rows.push('broad,iPhone,15');
    rows.push('medium,Samsung,15');
    rows.push('medium,MacBook,10');
  }
  rows.push('narrow,iphone,4');
  rows.push('narrow,samsung,4');
  rows.push('narrow,macbook,3');
  rows.push('narrow,tai nghe,3');
  rows.push('narrow,keychron,3');
  rows.push('nomatch,xyz123notfound,3');
  fs.writeFileSync(keywordsCsvPath, rows.join('\n') + '\n', 'utf8');
}

async function main() {
  const t0 = Date.now();
  const tables = await all(
    "SELECT name FROM sqlite_master WHERE type='table' AND name IN ('users','products','coupons','orders')",
  );
  if (tables.length !== 4) {
    throw new Error('EShop tables not initialized. Start backend (`node server.js`) first.');
  }

  const existingUsers = new Set(
    (await all("SELECT email FROM users WHERE email LIKE 'user%@eshop.com'")).map((r) => r.email),
  );
  const existingProds = new Set(
    (await all("SELECT name FROM products WHERE name LIKE 'Stress Product %'")).map((r) => r.name),
  );
  const existingOrders =
    ((await get("SELECT COUNT(*) AS cnt FROM orders WHERE shipping_address = 'Seeded stress order'")) || {}).cnt || 0;

  await run('BEGIN IMMEDIATE');
  try {
    const userStmt = db.prepare('INSERT INTO users(name,email,password,role) VALUES (?,?,?,?)');
    let insertedUsers = 0;
    for (let i = 1; i <= users; i++) {
      const email = `user${i}@eshop.com`;
      if (!existingUsers.has(email)) {
        await runStmt(userStmt, [`User ${i}`, email, 'Test1234!', 'user']);
        insertedUsers++;
      }
    }
    await finalizeStmt(userStmt);

    const prodStmt = db.prepare(
      'INSERT INTO products(name,price,description,imageUrl,category_id) VALUES (?,?,?,?,?)',
    );
    let insertedProducts = 0;
    for (let i = 1; i <= products; i++) {
      const name = `Stress Product ${String(i).padStart(5, '0')}`;
      if (!existingProds.has(name)) {
        const price = 600000 + (i % 250) * 100000;
        await runStmt(prodStmt, [
          name,
          price,
          buildDescription(i),
          `https://placehold.co/300x300/png?text=Stress+${i}`,
          (i % 3) + 1,
        ]);
        insertedProducts++;
      }
    }
    await finalizeStmt(prodStmt);

    await run(
      `INSERT INTO coupons(code,type,discount_value,min_order_amount,expired_at,is_active,max_uses_per_user)
       VALUES ('STRESS50K','fixed',50000,500000,'2099-12-31',1,100)
       ON CONFLICT(code) DO UPDATE SET type='fixed',discount_value=50000,
         min_order_amount=500000,expired_at='2099-12-31',is_active=1,max_uses_per_user=100`,
    );

    const userIdRows = await all("SELECT id FROM users WHERE email LIKE 'user%@eshop.com' ORDER BY id LIMIT ?", [
      users,
    ]);
    let insertedOrders = 0;
    if (orders > existingOrders && userIdRows.length > 0) {
      const toInsert = orders - existingOrders;
      const orderStmt = db.prepare(
        'INSERT INTO orders(user_id,total_amount,status,shipping_address) VALUES (?,?,?,?)',
      );
      const statuses = ['pending', 'confirmed', 'shipping', 'delivered'];
      for (let i = 0; i < toInsert; i++) {
        const uid = userIdRows[i % userIdRows.length].id;
        await runStmt(orderStmt, [uid, 600000 + (i % 50) * 150000, statuses[i % statuses.length], 'Seeded stress order']);
        insertedOrders++;
      }
      await finalizeStmt(orderStmt);
    }

    await run('COMMIT');

    const rows = await all("SELECT id,email,password FROM users WHERE email LIKE 'user%@eshop.com' ORDER BY id");
    const numbered = new Map(rows.map((row) => [row.email, row]));
    const selected = [];
    for (let i = 1; i <= users; i++) {
      const account = numbered.get(`user${i}@eshop.com`);
      if (!account) throw new Error(`Missing test account user${i}@eshop.com`);
      selected.push(account);
    }
    fs.writeFileSync(
      csvPath,
      'email,password,id\n' + selected.map((r) => `${r.email},${r.password},${r.id}`).join('\n') + '\n',
      'utf8',
    );
    writeKeywordsCsv(products);

    const totals = await get(`
      SELECT
        (SELECT count(*) FROM users) AS users,
        (SELECT count(*) FROM products) AS products,
        (SELECT count(*) FROM orders) AS orders,
        (SELECT count(*) FROM coupons) AS coupons
    `);
    const dbSizeMb = (fs.statSync(dbPath).size / (1024 * 1024)).toFixed(2);
    console.log(
      `[Profile ${profileName}] Seeded in ${Date.now() - t0} ms (+${insertedUsers} users, +${insertedProducts} products, +${insertedOrders} orders) | DB: ${totals.users} users, ${totals.products} products, ${totals.orders} orders (${dbSizeMb} MB)`,
    );
  } catch (err) {
    await run('ROLLBACK');
    throw err;
  }
}

main()
  .catch((err) => {
    console.error('Seed failed:', err.message);
    process.exitCode = 1;
  })
  .finally(() => db.close());
