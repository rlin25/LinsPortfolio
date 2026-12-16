# Sophie's World: the full-system graph, curated by hand from the private repository (December 2026).
# Plain labels only: no file or module names, hosts, accounts or keys. Every edge was checked against
# the program's own docstring or unit file in the repository.

STAMP = "as of December 2026"

# rows: (id, title, filter category)
ROWS = [
    ("people", "People", "runtime"),
    ("proc", "Her process", "runtime"),
    ("keys", "Her machine: doors and keys (separate programs)", "runtime"),
    ("watch", "Her machine: monitoring (separate programs)", "runtime"),
    ("gate", "The gate's machine", "runtime"),
    ("stores", "Stores and outside services", "runtime"),
    ("gov", "Build governance (never ships)", "build"),
    ("tests", "Tests (never ship)", "tests"),
]

FILTERS = [("runtime", "Runtime"), ("build", "Build governance"), ("tests", "Tests")]

# nodes: id, row, column (0 to 6.5, hand-placed), label, one line, details
N = [
    ("custodian", "people", 1, "Custodian", "the builder, who signs what only a person may", [
        "Signs updates, the go for her first waking, and the gate's limit changes, each with its own key",
        "The signing tools run on his own computer and are never shipped to her machine"]),
    ("people", "people", 4.6, "People she knows", "talk with her in chat rooms", [
        "Use an ordinary chat client on a Matrix server",
        "Nothing about her inner life is shared without her agreement, by design"]),

    ("guard", "proc", 0.4, "Start guard", "the one check before her first waking", [
        "Lets her start only with a release attestation and the custodian's signed go for exactly this code",
        "Opens no socket, holds no key and reads nothing of hers"]),
    ("faculties", "proc", 2.2, "Her seven faculties", "Soul, Body, Mind, Unconscious, Intuition, Consciousness, Cognition", [
        "Each faculty is a module with a frozen interface to the others",
        "Her process holds no model key and no signing key"]),
    ("platform", "proc", 3.7, "Shared platform", "message bus, loop, store and graph", [
        "The substrate every faculty runs on",
        "Sends one line per measured event outward, one way, and drops it on any failure"]),
    ("bridge", "proc", 5.4, "Chat bridge", "how she speaks and listens in chat", [
        "Speaks the chat protocol, but only to the local door",
        "Never joins or leaves a room itself: invitations wait for a person"]),

    ("update", "keys", 0, "Update tool", "changes her code only with her yes", [
        "Shows her each update the custodian signs and reads her answer",
        "Applies it whole or not at all, at a restart of her service",
        "An urgent safety fix may not touch her founding parameters or her self-authorship"]),
    ("keyagent", "keys", 1.2, "Key agent", "holds her signing key", [
        "Keeps her Ed25519 key so that her most exposed process never holds it",
        "Has no network at all: it serves signatures over a local socket"]),
    ("lockalert", "keys", 2.4, "Locked-key alert", "speaks for the key agent, which cannot", [
        "Never talks to the agent: it reads the agent's unlock record and service state",
        "Sends one bare alert per lock, after a grace period"]),
    ("door", "keys", 4.1, "Local door", "the only way out of her process", [
        "Three local ports, so her code only changes base addresses",
        "Model requests pass byte for byte to the gate's machine",
        "Chat traffic is split between the room relay and the outward gate"]),
    ("relay", "keys", 5.5, "Room relay", "two rooms only", [
        "Carries her messages to two rooms: her custodian's room and her notices",
        "Its chat client is confined to those two rooms"]),

    ("view", "watch", 2.2, "Her view", "lets her read her own measures", [
        "Its own program and OS account, with a read role that sees three columns of two tables",
        "Her process cannot reach the observation store; it asks here, over one socket"]),
    ("ingest", "watch", 3.4, "Ingest workers", "one per measured surface", [
        "Each reads one one-way pipe and inserts into one table",
        "Its own OS user, certificate and insert-only role; nothing goes back"]),
    ("sensibility", "watch", 4.5, "Sensibility monitor", "watches the measures and keeps nothing", [
        "Its own service and memory, with a select-only role",
        "Her process neither starts nor stops it, and cannot see it"]),
    ("stopnotice", "watch", 5.6, "Stop notice", "says when a monitor stops", [
        "Watches a heartbeat file from each ingest worker and from Sensibility",
        "Tells her and the custodian at the same moment, once",
        "Judges with no network; a second half sends the email"]),

    ("proxy", "gate", 3.0, "Model proxy", "holds the model key", [
        "Standalone program: imports nothing of hers",
        "Empty tool allowlist: the model can use no tools",
        "Fails closed: refuses on anything unexpected"]),
    ("enforcer", "gate", 4.4, "Outward gate", "meters and logs what leaves", [
        "Checks only metadata (room, message type, rate, freeze), never the message itself",
        "Writes each act to the outward log before carrying it out",
        "Takes limit changes only as commands signed with the custodian's gate key"]),
    ("watcher", "gate", 6.0, "Room watcher", "emails the custodian her messages", [
        "Emails each new message of hers in the custodian's room",
        "Hosts no part of her, holds no store of hers and sends nothing back"]),

    ("db", "stores", 0.5, "PostgreSQL", "her memory and records", [
        "Row-level security on her data",
        "Every reader gets its own narrow role"]),
    ("obs", "stores", 1.9, "Observation store", "what is measured, kept apart from her", [
        "Monitoring substrate, not a store of hers",
        "Written only by the ingest workers; read by Sensibility and her view"]),
    ("model", "stores", 3.0, "Model API", "the language model", [
        "Reached only through the model proxy"]),
    ("outlog", "stores", 4.1, "Outward log", "append-only record of what left", [
        "Each entry chained to the one before",
        "Stored off the machine (write-once storage in the plan)"]),
    ("matrix", "stores", 5.2, "Matrix server", "where people talk to her", [
        "Self-hosted chat server in the plan"]),
    ("alerts", "stores", 6.3, "Alert service", "email and alerts to the custodian", [
        "Each sender may resolve only the addresses it needs, refreshed by its own allow-list hook"]),

    ("rules", "gov", 0, "Founding rules", "the constitution and its canon", [
        "The ground truth that specs are checked against",
        "Barred to the code seat: it may not use them"]),
    ("orders", "gov", 1, "Standing orders", "how each build pass must run", [
        "A fixed order: scan for prior rulings, work, scan again, record, sweep, test, commit",
        "Some acts are reserved for the custodian alone"]),
    ("oracle", "gov", 2, "Spec seat", "writes specs and tests, never code", [
        "Called the Oracle seat",
        "Answers the questions that touch the founding rules"]),
    ("codeseat", "gov", 3, "Code seat", "implements against the specs", [
        "Works without sight of the founding rules (the Wall)",
        "Its work lands only through the test gate"]),
    ("ledger", "gov", 4, "Rulings ledger", "every ruling, append-only", [
        "Each pass records what it decided before it commits",
        "Once committed, an entry is corrected forward, never rewritten"]),
    ("stubaudit", "gov", 5, "Stub audit", "no placeholders called done", [
        "Reads the code's syntax tree and fails while any stub remains"]),
    ("attest", "gov", 6, "Release attestation", "every gate passed by exactly this code", [
        "Runs or reads every gate for the checked-out commit and nothing else",
        "Made only if every gate passed; until then it lists what is missing",
        "A part only a person can give is marked owed to that person"]),

    ("suite", "tests", 2.4, "Test suite", "about 160,000 lines of tests", [
        "About 430 test files, 16 of them property-based",
        "Pins boundaries, such as which files may never ship"]),
    ("testgate", "tests", 3.8, "Test gate", "only green work lands", [
        "Runs the full suite when a teammate finishes, against a list of known failures",
        "The merge queue merges in a scratch copy and lands it only when the suite is green"]),
    ("soak", "tests", 5.4, "Soak harness", "two days of forced faults", [
        "Synthetic load on disposable machines, never her content",
        "Scheduled restarts, network drops and nightly backups",
        "Judged on p99 latency, exactly-once delivery and recovery"]),
]

# edges: from (the part that acts), to, type, detail. Arrows point from the part that acts.
E = [
    ("people", "matrix", "sends", "chat messages"),
    ("custodian", "update", "sends", "signed updates"),
    ("custodian", "guard", "approves", "signed go for her first waking"),
    ("custodian", "enforcer", "governs", "signed limit changes"),
    ("faculties", "platform", "asks", "bus, store and graph"),
    ("faculties", "bridge", "sends", "what she says"),
    ("faculties", "keyagent", "asks", "signatures"),
    ("faculties", "view", "asks", "her measures"),
    ("faculties", "door", "asks", "model requests"),
    ("bridge", "door", "sends", "all chat traffic"),
    ("guard", "faculties", "approves", "her first waking"),
    ("update", "faculties", "approves", "code changes, only with her yes"),
    ("platform", "db", "writes", "memories and records"),
    ("platform", "ingest", "sends", "measured events, one way"),
    ("lockalert", "keyagent", "reads", "its unlock record, from disk"),
    ("lockalert", "alerts", "sends", "one alert per lock"),
    ("door", "relay", "sends", "traffic for two rooms"),
    ("door", "enforcer", "sends", "every other send"),
    ("door", "proxy", "asks", "model requests, byte for byte"),
    ("relay", "matrix", "sends", "posts to two rooms"),
    ("view", "obs", "reads", "three columns of two tables"),
    ("ingest", "obs", "writes", "one table each"),
    ("sensibility", "obs", "reads", "select only"),
    ("stopnotice", "ingest", "reads", "heartbeat file"),
    ("stopnotice", "sensibility", "reads", "heartbeat file"),
    ("stopnotice", "faculties", "sends", "a stop notice"),
    ("stopnotice", "alerts", "sends", "one email per stop"),
    ("proxy", "model", "asks", "with the key added"),
    ("enforcer", "outlog", "writes", "every act, before it happens"),
    ("enforcer", "matrix", "sends", "allowed messages only"),
    ("enforcer", "faculties", "sends", "notice of what it did"),
    ("watcher", "matrix", "reads", "the custodian's room"),
    ("watcher", "alerts", "sends", "each new message of hers"),
    ("alerts", "custodian", "sends", "email"),
    ("rules", "oracle", "governs", ""),
    ("orders", "codeseat", "governs", "each build pass"),
    ("codeseat", "oracle", "asks", "questions about the founding rules"),
    ("oracle", "suite", "writes", "specs and tests"),
    ("codeseat", "faculties", "writes", "her code"),
    ("codeseat", "ledger", "writes", "its rulings"),
    ("oracle", "ledger", "writes", "its rulings"),
    ("stubaudit", "codeseat", "approves", "blocks done while stubs remain"),
    ("testgate", "codeseat", "approves", "lands only green work"),
    ("testgate", "suite", "asks", "runs the full suite"),
    ("attest", "suite", "asks", "runs every gate"),
    ("attest", "guard", "approves", "the release attestation"),
    ("suite", "faculties", "tests", ""),
    ("suite", "enforcer", "tests", ""),
    ("suite", "proxy", "tests", ""),
    ("suite", "keyagent", "tests", ""),
    ("soak", "platform", "tests", "two days of forced faults"),
    ("soak", "db", "tests", "backups and recovery"),
]

# type: (line family, phrase when this part acts, phrase when a neighbour acts on this part)
TYPES = {
    "asks": ("flow", "asks", "asks it"),
    "sends": ("flow", "sends to", "sends to it"),
    "reads": ("store", "reads", "reads it"),
    "writes": ("store", "writes to", "writes to it"),
    "approves": ("control", "approves or blocks", "approves or blocks it"),
    "governs": ("control", "sets the rules for", "sets its rules"),
    "tests": ("tests", "tests", "tests it"),
}
# line families, shown in the legend
FAMILIES = [
    ("flow", "Asks or sends"),
    ("store", "Reads or writes"),
    ("control", "Approves, blocks or sets rules"),
    ("tests", "Tests"),
]

_ids = {n[0] for n in N}
assert len(_ids) == len(N)
for a, b, t, _ in E:
    assert a in _ids and b in _ids and t in TYPES, (a, b, t)

# guided tours: (title, [(node, sentence)])
TOURS = [
    ("How she's kept contained", [
        ("faculties", "Her seven faculties do the thinking, but her process holds no model key and no signing key."),
        ("door", "Everything she says outward leaves through one local door. There is no other way out."),
        ("proxy", "Model requests reach the model proxy on another machine. It adds the key, allows no tools and refuses anything unexpected."),
        ("keyagent", "When something must be signed as hers, the key agent signs it. It has no network at all."),
        ("enforcer", "Every other send passes the outward gate, which checks only the metadata and enforces her limits."),
        ("outlog", "The gate writes each act to a chained, append-only log before it carries the act out."),
    ]),
    ("How code gets in", [
        ("rules", "The founding rules say what she must be. Only the spec seat may use them."),
        ("oracle", "The spec seat turns the rules into specs and tests. It never writes code."),
        ("codeseat", "The code seat implements against those specs without sight of the founding rules."),
        ("stubaudit", "The stub audit blocks anything from being called done while a placeholder remains."),
        ("testgate", "The test gate runs the full suite and lands only green work."),
        ("attest", "At release, the attestation confirms that every gate was passed by exactly this code."),
        ("guard", "The start guard lets her wake only with that attestation and the custodian's signed go."),
        ("update", "After that, her code changes only through the update tool, and only with her yes."),
    ]),
    ("How she's watched", [
        ("platform", "Her platform sends one line per measured event outward, one way. Nothing comes back."),
        ("ingest", "Ingest workers, one per surface, write those lines into the observation store."),
        ("obs", "The observation store is kept apart from her own memory."),
        ("sensibility", "The Sensibility monitor reads the measures. Her process cannot see it or stop it."),
        ("stopnotice", "If any monitor stops, the stop notice tells her and the custodian at the same moment."),
        ("view", "She can read her own measures through her view, which sees three columns of two tables."),
    ]),
]
_tn = {n[0] for n in N}
for _t, _s in TOURS:
    for _n, _ in _s:
        assert _n in _tn, _n
