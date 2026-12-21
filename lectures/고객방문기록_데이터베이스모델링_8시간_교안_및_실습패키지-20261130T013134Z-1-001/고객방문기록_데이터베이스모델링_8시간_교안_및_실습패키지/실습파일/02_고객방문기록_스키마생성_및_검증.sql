-- ============================================================================
-- [실습용 SQL 스크립트] 고객 방문 및 구매 기록 기반 데이터베이스 모델링
-- 대상 DBMS: MySQL 8.0+ (이것이 MySQL이다 Ch03, Ch04, Ch08 연계)
-- ============================================================================

-- 1. 데이터베이스(스키마) 생성 및 선택
DROP DATABASE IF EXISTS customer_visit_db;
CREATE DATABASE customer_visit_db DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE customer_visit_db;

-- 2. 물리적 데이터 모델링 기반 테이블 생성 (DDL)
-- 2-1. 고객 테이블 (부모 엔터티)
CREATE TABLE customer (
    customer_id   VARCHAR(10)  NOT NULL COMMENT '고객 고유 식별자 (PK)',
    customer_name VARCHAR(50)  NOT NULL COMMENT '고객명',
    phone         VARCHAR(20)  NOT NULL COMMENT '연락처 (유니크)',
    email         VARCHAR(100) NOT NULL COMMENT '이메일 주소',
    grade         VARCHAR(20)  NOT NULL DEFAULT '신규' COMMENT '고객 등급 (신규/일반/우수/VIP)',
    address       VARCHAR(255) NOT NULL COMMENT '기본 배송지 주소',
    created_at    DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '등록일시',
    PRIMARY KEY (customer_id),
    UNIQUE KEY uq_customer_phone (phone),
    UNIQUE KEY uq_customer_email (email),
    CONSTRAINT chk_customer_grade CHECK (grade IN ('신규', '일반', '우수', 'VIP'))
) ENGINE=InnoDB COMMENT='고객 마스터 테이블';

-- 2-2. 상품 테이블 (부모 엔터티)
CREATE TABLE product (
    product_id   VARCHAR(10)  NOT NULL COMMENT '상품 고유 식별자 (PK)',
    product_name VARCHAR(100) NOT NULL COMMENT '상품명',
    category     VARCHAR(50)  NOT NULL COMMENT '상품 카테고리',
    unit_price   INT          NOT NULL COMMENT '상품 단가 (원)',
    PRIMARY KEY (product_id),
    CONSTRAINT chk_product_price CHECK (unit_price >= 0)
) ENGINE=InnoDB COMMENT='상품 마스터 테이블';

-- 2-3. 고객 방문 기록 테이블 (자식 엔터티: 고객과 1:N 관계)
CREATE TABLE visit_log (
    visit_id     VARCHAR(15) NOT NULL COMMENT '방문 고유 번호 (PK)',
    customer_id  VARCHAR(10) NOT NULL COMMENT '방문 고객 ID (FK)',
    visited_at   DATETIME    NOT NULL COMMENT '방문 일시',
    visit_status VARCHAR(20) NOT NULL COMMENT '방문 결과 상태 (단순방문/장바구니이탈/구매전환)',
    PRIMARY KEY (visit_id),
    INDEX idx_visit_customer (customer_id),
    CONSTRAINT fk_visit_customer FOREIGN KEY (customer_id)
        REFERENCES customer (customer_id)
        ON UPDATE CASCADE
        ON DELETE RESTRICT
) ENGINE=InnoDB COMMENT='고객 방문 이력 테이블';

-- 2-4. 주문 상세 테이블 (자식 엔터티: 방문 및 상품과 1:N 관계)
CREATE TABLE orders (
    order_id        VARCHAR(15) NOT NULL COMMENT '주문 고유 번호 (PK)',
    visit_id        VARCHAR(15) NOT NULL COMMENT '연계 방문 번호 (FK)',
    product_id      VARCHAR(10) NOT NULL COMMENT '구매 상품 ID (FK)',
    quantity        INT         NOT NULL DEFAULT 1 COMMENT '구매 수량',
    total_amount    INT         NOT NULL COMMENT '총 결제 금액',
    payment_method  VARCHAR(20) NOT NULL COMMENT '결제 수단',
    delivery_status VARCHAR(20) NOT NULL DEFAULT '배송준비' COMMENT '배송 처리 상태',
    PRIMARY KEY (order_id),
    INDEX idx_order_visit (visit_id),
    INDEX idx_order_product (product_id),
    CONSTRAINT fk_order_visit FOREIGN KEY (visit_id)
        REFERENCES visit_log (visit_id)
        ON UPDATE CASCADE
        ON DELETE RESTRICT,
    CONSTRAINT fk_order_product FOREIGN KEY (product_id)
        REFERENCES product (product_id)
        ON UPDATE CASCADE
        ON DELETE RESTRICT,
    CONSTRAINT chk_order_qty CHECK (quantity > 0)
) ENGINE=InnoDB COMMENT='방문 기반 상품 주문 테이블';

-- 3. 정규화 데이터 적재 (DML - INSERT)
-- 주의: 참조 무결성 제약조건에 의해 부모 테이블(customer, product)부터 먼저 삽입해야 함
INSERT INTO customer (customer_id, customer_name, phone, email, grade, address) VALUES
('CUST001', '김민수', '010-1234-5678', 'minsu@example.com', 'VIP', '서울시 강남구 테헤란로 123'),
('CUST002', '이서연', '010-2345-6789', 'seoyeon@example.com', '일반', '경기도 성남시 분당구 판교역로 45'),
('CUST003', '박지훈', '010-3456-7890', 'jihoon@example.com', '우수', '부산시 해운대구 센텀중앙로 78'),
('CUST004', '최유진', '010-4567-8901', 'yujin@example.com', '일반', '대구시 수성구 달구벌대로 210'),
('CUST005', '정우성', '010-5678-9012', 'woosung@example.com', 'VIP', '인천시 연수구 컨벤시아대로 90'),
('CUST006', '한지민', '010-6789-0123', 'jimin@example.com', '신규', '광주시 서구 상무중앙로 55'),
('CUST007', '강동원', '010-7890-1234', 'dongwon@example.com', '일반', '대전시 유성구 대학로 101');

INSERT INTO product (product_id, product_name, category, unit_price) VALUES
('PROD001', '노트북', '전자기기', 1500000),
('PROD002', '무선마우스', '주변기기', 35000),
('PROD003', '기계식키보드', '주변기기', 120000),
('PROD004', 'USB-C 허브', '주변기기', 45000),
('PROD005', '모니터 27인치', '전자기기', 320000),
('PROD006', '모니터암', '사무용품', 65000),
('PROD007', '노트북 거치대', '사무용품', 28000),
('PROD008', '웹캠 4K', '주변기기', 110000),
('PROD009', '외장SSD 1TB', '저장장치', 135000);

INSERT INTO visit_log (visit_id, customer_id, visited_at, visit_status) VALUES
('V2026-001', 'CUST001', '2026-11-01 10:15:00', '구매전환'),
('V2026-002', 'CUST002', '2026-11-01 11:30:00', '단순방문'),
('V2026-003', 'CUST001', '2026-11-02 14:20:00', '구매전환'),
('V2026-004', 'CUST003', '2026-11-02 16:05:00', '구매전환'),
('V2026-005', 'CUST004', '2026-11-03 09:40:00', '장바구니이탈'),
('V2026-006', 'CUST002', '2026-11-03 13:10:00', '구매전환'),
('V2026-007', 'CUST005', '2026-11-04 15:50:00', '구매전환'),
('V2026-008', 'CUST003', '2026-11-04 18:20:00', '구매전환'),
('V2026-009', 'CUST006', '2026-11-05 11:00:00', '단순방문'),
('V2026-010', 'CUST001', '2026-11-05 17:45:00', '구매전환'),
('V2026-011', 'CUST005', '2026-11-06 10:10:00', '구매전환'),
('V2026-012', 'CUST007', '2026-11-06 14:30:00', '구매전환');

INSERT INTO orders (order_id, visit_id, product_id, quantity, total_amount, payment_method, delivery_status) VALUES
('ORD001', 'V2026-001', 'PROD001', 1, 1500000, '카드결제', '배송완료'),
('ORD002', 'V2026-003', 'PROD002', 2, 70000, '카드결제', '배송완료'),
('ORD003', 'V2026-004', 'PROD003', 1, 120000, '계좌이체', '배송중'),
('ORD004', 'V2026-006', 'PROD004', 1, 45000, '간편결제', '배송완료'),
('ORD005', 'V2026-007', 'PROD005', 2, 640000, '카드결제', '배송완료'),
('ORD006', 'V2026-008', 'PROD006', 1, 65000, '카드결제', '배송완료'),
('ORD007', 'V2026-010', 'PROD007', 1, 28000, '간편결제', '배송준비'),
('ORD008', 'V2026-011', 'PROD008', 1, 110000, '카드결제', '배송완료'),
('ORD009', 'V2026-012', 'PROD009', 2, 270000, '계좌이체', '배송완료');

-- 4. 모델링 검증 쿼리 (JOIN을 통한 원본 뷰 복원 및 분석)
-- 4-1. 비구매 방문 이력을 포함한 전체 방문/주문 통합 조회 (LEFT JOIN)
SELECT
    v.visit_id AS 방문번호,
    v.visited_at AS 방문일시,
    c.customer_name AS 고객명,
    c.grade AS 고객등급,
    v.visit_status AS 방문상태,
    IFNULL(p.product_name, '-') AS 구매상품명,
    IFNULL(o.quantity, 0) AS 구매수량,
    IFNULL(o.total_amount, 0) AS 결제금액
FROM visit_log v
INNER JOIN customer c ON v.customer_id = c.customer_id
LEFT JOIN orders o ON v.visit_id = o.visit_id
LEFT JOIN product p ON o.product_id = p.product_id
ORDER BY v.visit_id;

-- 4-2. 고객별 총 방문 횟수 및 누적 구매 금액 집계
SELECT
    c.customer_id,
    c.customer_name,
    c.grade,
    COUNT(DISTINCT v.visit_id) AS 총방문횟수,
    COUNT(o.order_id) AS 구매건수,
    IFNULL(SUM(o.total_amount), 0) AS 누적결제금액
FROM customer c
LEFT JOIN visit_log v ON c.customer_id = v.customer_id
LEFT JOIN orders o ON v.visit_id = o.visit_id
GROUP BY c.customer_id, c.customer_name, c.grade
ORDER BY 누적결제금액 DESC;
