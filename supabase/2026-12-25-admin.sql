-- Admin page (/admin/): tables, and access for the owner's login only.
-- Being signed in is not enough: the user must also be listed in public.admins.
-- After creating the owner's user in Authentication, run once:
--   insert into public.admins (user_id) select id from auth.users where email = '<owner email>';

create table public.admins (user_id uuid primary key references auth.users (id) on delete cascade);

create table public.customers (
  id bigint generated always as identity primary key,
  created_at timestamptz not null default now(),
  name text not null check (char_length(name) between 2 and 80),
  business text check (char_length(business) <= 120),
  phone text check (phone ~ '^[0-9+ ()-]{10,18}$'),
  instagram text check (char_length(instagram) <= 60),
  city text check (char_length(city) <= 60),
  source text not null default 'whatsapp' check (source in ('website', 'whatsapp', 'instagram', 'reference', 'other')),
  notes text check (char_length(notes) <= 2000)
);

create table public.jobs (
  id bigint generated always as identity primary key,
  created_at timestamptz not null default now(),
  customer_id bigint not null references public.customers (id) on delete restrict,
  title text not null check (char_length(title) between 2 and 120),
  kind text not null check (kind in ('website', 'video', 'growth', 'other')),
  amount integer not null check (amount >= 0),
  due_on date,
  total integer not null default 1 check (total between 1 and 500),
  done integer not null default 0 check (done between 0 and total),
  status text not null default 'todo' check (status in ('todo', 'doing', 'review', 'done', 'cancelled')),
  notes text check (char_length(notes) <= 2000)
);
create index jobs_customer on public.jobs (customer_id);

create table public.payments (
  id bigint generated always as identity primary key,
  created_at timestamptz not null default now(),
  customer_id bigint not null references public.customers (id) on delete restrict,
  amount integer not null check (amount > 0),
  paid_on date not null,
  method text not null default 'upi' check (method in ('upi', 'cash', 'bank', 'other')),
  note text check (char_length(note) <= 300)
);
create index payments_customer on public.payments (customer_id);

create table public.expenses (
  id bigint generated always as identity primary key,
  created_at timestamptz not null default now(),
  title text not null check (char_length(title) between 2 and 120),
  amount integer not null check (amount > 0),
  spent_on date not null,
  category text not null default 'tools' check (category in ('tools', 'ads', 'travel', 'freelancer', 'other'))
);

-- Prices shown on the website. Anyone can read them; keys match admin/prices.json.
create table public.prices (
  key text primary key,
  amount integer not null check (amount between 1 and 10000000)
);
insert into public.prices (key, amount) values
  ('landing_min', 8000),
  ('landing_max', 12000),
  ('business_min', 15000),
  ('business_max', 25000),
  ('system_min', 30000),
  ('system_max', 35000),
  ('yearly_min', 4000),
  ('yearly_max', 5000),
  ('reel', 1100),
  ('video_basic', 7500),
  ('video_standard', 13000),
  ('video_pro', 24000),
  ('script', 200),
  ('starter', 15000),
  ('growth', 35000),
  ('full', 55000);

-- Enquiries: also hold people who come on WhatsApp or Instagram, added by hand.
-- Visitors keep column-level insert on name, phone, service, message and page only.
alter table public.enquiries
  alter column phone drop not null,
  add column instagram text check (char_length(instagram) <= 60),
  add column source text not null default 'website' check (source in ('website', 'whatsapp', 'instagram', 'reference', 'other')),
  add column follow_up_on date,
  add column notes text check (char_length(notes) <= 2000),
  add column customer_id bigint references public.customers (id) on delete set null,
  add constraint enquiries_reachable check (phone is not null or instagram is not null);
create index enquiries_customer on public.enquiries (customer_id);

alter table public.admins enable row level security;
alter table public.customers enable row level security;
alter table public.jobs enable row level security;
alter table public.payments enable row level security;
alter table public.expenses enable row level security;
alter table public.prices enable row level security;

revoke all on public.admins, public.customers, public.jobs, public.payments, public.expenses, public.prices from anon, authenticated;
grant select on public.admins to authenticated;
grant select, insert, update, delete on public.customers, public.jobs, public.payments, public.expenses, public.enquiries to authenticated;

grant select on public.prices to anon, authenticated;
grant insert, update on public.prices to authenticated;

create policy "see own admin row" on public.admins for select to authenticated using (user_id = (select auth.uid()));

create policy "admin only" on public.customers for all to authenticated using ((select auth.uid()) in (select user_id from public.admins)) with check ((select auth.uid()) in (select user_id from public.admins));
create policy "admin only" on public.jobs for all to authenticated using ((select auth.uid()) in (select user_id from public.admins)) with check ((select auth.uid()) in (select user_id from public.admins));
create policy "admin only" on public.payments for all to authenticated using ((select auth.uid()) in (select user_id from public.admins)) with check ((select auth.uid()) in (select user_id from public.admins));
create policy "admin only" on public.expenses for all to authenticated using ((select auth.uid()) in (select user_id from public.admins)) with check ((select auth.uid()) in (select user_id from public.admins));
create policy "admin only" on public.enquiries for all to authenticated using ((select auth.uid()) in (select user_id from public.admins)) with check ((select auth.uid()) in (select user_id from public.admins));
create policy "anyone can read" on public.prices for select to anon, authenticated using (true);
create policy "admin adds" on public.prices for insert to authenticated with check ((select auth.uid()) in (select user_id from public.admins));
create policy "admin changes" on public.prices for update to authenticated using ((select auth.uid()) in (select user_id from public.admins)) with check ((select auth.uid()) in (select user_id from public.admins));

comment on table public.enquiries is 'Website form, plus leads added by hand in /admin/. Visitors can only insert.';
