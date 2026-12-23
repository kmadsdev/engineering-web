# A throwaway PostgreSQL for steps 4 to 6: own folder, no network, gone at the end. Needs PostgreSQL 15 or later.
import os, shutil, subprocess, tempfile
MAC = "/opt/homebrew/opt/postgresql@17/bin"
BIN = MAC if os.path.exists(MAC) else os.path.dirname(os.path.realpath(shutil.which("initdb") or "/usr/lib/postgresql/17/bin/initdb"))

class Connection:                                            # one psql that stays open = one connection of the pool
    def __init__(self, home, role):
        self.p = subprocess.Popen([BIN + "/psql", "-h", home, "-U", role, "-d", "postgres", "-X", "-q", "-At", "-F", " | "],
                                  stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1)
        self("\\set VERBOSITY terse")
    def __call__(self, sql):
        self.p.stdin.write(sql + "\n\\echo ---done\n"); self.p.stdin.flush()
        lines = list(iter(lambda: self.p.stdout.readline().rstrip("\n"), "---done"))
        return "\n".join(lines) or "(nothing)"

class Postgres:
    def __enter__(self):
        self.home, self.open = tempfile.mkdtemp(prefix="folha", dir="/tmp"), []
        self.run("initdb", "-D", self.home + "/data", "-U", "admin", "-A", "trust", "--locale=C")
        self.run("pg_ctl", "-D", self.home + "/data", "-l", self.home + "/log", "-o", f"-c listen_addresses='' -k {self.home}", "-w", "start")
        return self
    def run(self, tool, *args): subprocess.run([f"{BIN}/{tool}", *args], check=True, stdout=subprocess.DEVNULL)
    def connect(self, role):
        self.open.append(Connection(self.home, role)); return self.open[-1]
    def __exit__(self, *error):
        for c in self.open: c.p.stdin.close(); c.p.wait()
        self.run("pg_ctl", "-D", self.home + "/data", "-m", "fast", "-w", "stop"); shutil.rmtree(self.home)

SETUP = """
CREATE ROLE folha_owner LOGIN;  -- owns the tables and changes them
CREATE ROLE folha_app   LOGIN;  -- answers the customers' requests, owns nothing
GRANT CREATE ON SCHEMA public TO folha_owner;
SET ROLE folha_owner;
CREATE TABLE invoices (tenant_id bigint, id bigint, customer text, euros int, PRIMARY KEY (tenant_id, id));
INSERT INTO invoices VALUES (12, 90210, 'Mar Azul Travel', 14400), (12, 90211, 'Tennis Club', 2100), (4711, 31007, 'Lopes Wedding', 5200);
GRANT SELECT, INSERT, UPDATE, DELETE ON invoices TO folha_app;
"""
POLICY = """
ALTER TABLE invoices ENABLE ROW LEVEL SECURITY;
ALTER TABLE invoices FORCE ROW LEVEL SECURITY;  -- for the owner too
CREATE POLICY own_rows ON invoices
  USING      (tenant_id = current_setting('app.tenant')::bigint)   -- which rows can be seen
  WITH CHECK (tenant_id = current_setting('app.tenant')::bigint);  -- which rows can be written
"""
