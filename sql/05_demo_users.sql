-- ============================================================================
-- PeopleMayLearn. Файл 5: демо-доступ для веб-приложения
-- Запускать ПОСЛЕ 03_seed.sql (на чистой базе: 01 -> 02 -> 03 -> 05).
-- Задаёт всем тестовым пользователям пароль demo123 и продлевает тестовые подписки,
-- чтобы Premium и тариф репетитора не истекли к защите.
-- Входы: admin@peoplemaylearn.test, tutor1@peoplemaylearn.test (Pro), tutor2@peoplemaylearn.test (Free),
--        ivanov@..., makarova@..., orlov@..., belova@..., gromov@..., zaytseva@..., volkov@... , krylova@... (Premium)
-- ============================================================================
SET search_path TO pml;
UPDATE app_user SET password_hash = 'pbkdf2:sha256:1000000$nsqUJjJwSyK8s4uo$4008406ee470734ce36ae8754c0eab6dcacedd632de100978e075eaa3852d111';
UPDATE subscription SET ends_at = DATE '2027-06-30' WHERE status = 'active';
