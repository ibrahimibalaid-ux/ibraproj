-- ==============================================================================
-- OPTION B (PRO) - MULTI-TENANT AVEC ORG_MEMBERS
-- ==============================================================================
-- Ce script configure une structure multi-tenant robuste pour Supabase.
-- Il permet de gérer des organisations, des membres avec rôles, et sécurise
-- les données métier (ex: labs) via RLS et des fonctions helper.

-- 1. TABLES DE BASE (ORGANISATIONS & MEMBRES)
-- ==============================================================================

-- Table: ORGANIZATIONS
create table if not exists public.organizations (
  id uuid default gen_random_uuid() primary key,
  name text not null,
  created_at timestamptz default now()
);

alter table public.organizations enable row level security;

-- Table: ORG_MEMBERS
create table if not exists public.org_members (
  org_id uuid references public.organizations(id) on delete cascade,
  user_id uuid references auth.users(id) on delete cascade,
  role text not null check (role in ('owner', 'admin', 'viewer')),
  created_at timestamptz default now(),
  primary key (org_id, user_id)
);

alter table public.org_members enable row level security;

-- 2. FONCTIONS HELPER (SECURITY DEFINER / STABLE)
-- ==============================================================================
-- Ces fonctions simplifient les politiques RLS et évitent la duplication de logique.

-- Vérifie si l'utilisateur est membre de l'organisation (tout rôle)
create or replace function public.is_org_member(_org uuid)
returns boolean
language sql security definer stable as $$
  select exists (
    select 1 from public.org_members m
    where m.org_id = _org
    and m.user_id = auth.uid()
  );
$$;

-- Vérifie si l'utilisateur est admin ou owner de l'organisation
create or replace function public.is_org_admin(_org uuid)
returns boolean
language sql security definer stable as $$
  select exists (
    select 1 from public.org_members m
    where m.org_id = _org
    and m.user_id = auth.uid()
    and m.role in ('owner', 'admin')
  );
$$;

-- 3. POLITIQUES RLS SUR LES TABLES D'INFRASTRUCTURE
-- ==============================================================================

-- Organizations : Lecture pour les membres
create policy "Members can view their organizations"
on public.organizations for select
using (
  exists (
    select 1 from public.org_members m
    where m.org_id = id
    and m.user_id = auth.uid()
  )
);

-- Org Members : Lecture pour les membres de la même org
create policy "Members can view other members of their org"
on public.org_members for select
using (
  public.is_org_member(org_id)
);

-- 4. EXEMPLE D'APPLICATION SUR UNE TABLE MÉTIER (LABS)
-- ==============================================================================

-- Table Métier Exemple : LABS
create table if not exists public.labs (
  id uuid default gen_random_uuid() primary key,
  org_id uuid not null references public.organizations(id),
  name text not null,
  status text default 'draft',
  created_at timestamptz default now()
);

alter table public.labs enable row level security;

-- Politique : LECTURE (Tout membre de l'org peut voir)
create policy "labs_select_org"
on public.labs for select
using (public.is_org_member(org_id));

-- Politique : INSERTION (Tout membre peut créer dans son org)
create policy "labs_insert_org"
on public.labs for insert
with check (public.is_org_member(org_id));

-- Politique : MODIFICATION (Admin/Owner seulement)
create policy "labs_update_admin"
on public.labs for update
using (public.is_org_admin(org_id))
with check (public.is_org_admin(org_id));

-- Politique : SUPPRESSION (Admin/Owner seulement)
create policy "labs_delete_admin"
on public.labs for delete
using (public.is_org_admin(org_id));

-- ==============================================================================
-- FIN DE LA CONFIGURATION MULTI-TENANT
-- ==============================================================================
