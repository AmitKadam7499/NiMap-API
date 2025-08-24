-- See README for model explanations. This is a reference DDL.
CREATE TABLE core_client (
    id SERIAL PRIMARY KEY,
    client_name VARCHAR(255) UNIQUE NOT NULL,
    created_at TIMESTAMPTZ NOT NULL,
    updated_at TIMESTAMPTZ NOT NULL,
    created_by_id INTEGER NOT NULL REFERENCES auth_user(id) DEFERRABLE INITIALLY DEFERRED
);

CREATE TABLE core_project (
    id SERIAL PRIMARY KEY,
    project_name VARCHAR(255) NOT NULL,
    client_id INTEGER NOT NULL REFERENCES core_client(id) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    created_at TIMESTAMPTZ NOT NULL,
    updated_at TIMESTAMPTZ NOT NULL,
    created_by_id INTEGER NOT NULL REFERENCES auth_user(id) DEFERRABLE INITIALLY DEFERRED,
    CONSTRAINT unique_project_per_client UNIQUE (project_name, client_id)
);

CREATE TABLE core_project_users (
    id SERIAL PRIMARY KEY,
    project_id INTEGER NOT NULL REFERENCES core_project(id) ON DELETE CASCADE DEFERRABLE INITIALLY DEFERRED,
    user_id INTEGER NOT NULL REFERENCES auth_user(id) DEFERRABLE INITIALLY DEFERRED,
    CONSTRAINT core_project_users_unique UNIQUE (project_id, user_id)
);
