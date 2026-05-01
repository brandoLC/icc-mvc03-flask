CREATE DATABASE IF NOT EXISTS mvc03_db
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE mvc03_db;

CREATE TABLE IF NOT EXISTS productos (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nombre VARCHAR(100) NOT NULL,
  descripcion TEXT,
  precio DECIMAL(10,2) NOT NULL DEFAULT 0.00,
  stock INT NOT NULL DEFAULT 0,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

INSERT INTO productos (nombre, descripcion, precio, stock) VALUES
  ('Laptop HP Pavilion', 'Laptop con procesador Intel i7, 16GB RAM, SSD 512GB', 3499.90, 15),
  ('Mouse Inalámbrico Logitech', 'Mouse ergonómico con sensor óptico de alta precisión', 89.50, 120),
  ('Teclado Mecánico Redragon', 'Teclado RGB con switches azules retroiluminado', 249.00, 45),
  ('Monitor LG 27"', 'Monitor IPS Full HD 75Hz con HDMI y DisplayPort', 1199.00, 25),
  ('Auriculares Sony WH-1000XM4', 'Auriculares inalámbricos con cancelación de ruido', 1599.00, 8);
