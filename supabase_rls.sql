-- ==============================================================================
-- GUIDE DE SÉCURISATION SUPABASE (ROW LEVEL SECURITY - RLS)
-- Auteur : IBRAHIMI BALAID
-- Projet : Security Suite Audit
-- ==============================================================================

-- 1. ACTIVATION DE RLS (Obligatoire pour toutes les tables publiques)
-- ==============================================================================
-- Ne jamais laisser une table publique sans RLS, sinon elle est accessible à tous (si la clé anon est utilisée).

ALTER TABLE public.profiles ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.posts ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.todos ENABLE ROW LEVEL SECURITY;

-- 2. POLITIQUES DE SÉCURITÉ (POLICIES)
-- ==============================================================================

-- ------------------------------------------------------------------------------
-- Table: PROFILES (Données utilisateurs)
-- ------------------------------------------------------------------------------
-- Lecture : Tout le monde peut voir les profils (ou restreindre aux connectés)
CREATE POLICY "Public profiles are viewable by everyone" 
ON public.profiles FOR SELECT 
USING ( true );

-- Modification : Un utilisateur ne peut modifier que son propre profil
CREATE POLICY "Users can update own profile" 
ON public.profiles FOR UPDATE 
USING ( auth.uid() = id );

-- ------------------------------------------------------------------------------
-- Table: TODOS (Données privées)
-- ------------------------------------------------------------------------------
-- Lecture : Un utilisateur ne voit que ses propres tâches
CREATE POLICY "Users can view own todos" 
ON public.todos FOR SELECT 
USING ( auth.uid() = user_id );

-- Insertion : Un utilisateur ne peut créer des tâches que pour lui-même
CREATE POLICY "Users can insert own todos" 
ON public.todos FOR INSERT 
WITH CHECK ( auth.uid() = user_id );

-- Modification : Un utilisateur ne peut modifier que ses propres tâches
CREATE POLICY "Users can update own todos" 
ON public.todos FOR UPDATE 
USING ( auth.uid() = user_id );

-- Suppression : Un utilisateur ne peut supprimer que ses propres tâches
CREATE POLICY "Users can delete own todos" 
ON public.todos FOR DELETE 
USING ( auth.uid() = user_id );

-- 3. SÉCURISATION AVANCÉE (Best Practices)
-- ==============================================================================

-- Fonction utilitaire pour vérifier si l'utilisateur est admin (si rôle custom)
-- CREATE OR REPLACE FUNCTION is_admin()
-- RETURNS boolean AS $$
--   SELECT EXISTS (
--     SELECT 1 FROM public.profiles 
--     WHERE id = auth.uid() AND role = 'admin'
--   );
-- $$ LANGUAGE sql SECURITY DEFINER;

-- Exemple de politique Admin
-- CREATE POLICY "Admins can do everything" 
-- ON public.todos FOR ALL 
-- USING ( is_admin() );

-- 4. PRÉVENTION DES FUITES (Views/Functions)
-- ==============================================================================
-- Toujours utiliser 'SECURITY INVOKER' sur les vues pour respecter les RLS sous-jacentes.
-- Toujours utiliser 'SECURITY DEFINER' avec précaution sur les fonctions (accès root).
