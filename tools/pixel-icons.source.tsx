// Pixel icons drawn on a 16x16 grid. Each string row is one line of pixels:
// letters map to palette colors, "." is transparent.

const PALETTE: Record<string, string> = {
  k: "#030a1c", // outline
  p: "#4cc9ff", // blue
  P: "#9ae6ff", // light blue
  d: "#2a7bb0", // dark blue
  m: "#6ef2b1", // mint
  M: "#2f8f69", // dark mint
  w: "#efe6ff", // white
  g: "#8fa8cf", // grey
  l: "#cfe4ff", // ice
  v: "#26457d", // navy
  a: "#ffc56b", // amber
}

function Pixels({ rows, size = 48, title }: { rows: string[]; size?: number; title?: string }) {
  const h = rows.length
  const w = rows[0].length
  return (
    <svg viewBox={`0 0 ${w} ${h}`} width={size} height={(size * h) / w} shapeRendering="crispEdges" aria-hidden={!title} role={title ? "img" : undefined}>
      {title && <title>{title}</title>}
      {rows.flatMap((row, y) =>
        row.split("").map((ch, x) => (ch === "." ? null : <rect key={`${x}-${y}`} x={x} y={y} width={1} height={1} fill={PALETTE[ch]} />)),
      )}
    </svg>
  )
}

const FOLDER = [
  "................",
  ".kkkkk..........",
  "kPPPPPk.........",
  "kpppppkkkkkkkkk.",
  "kPPPPPPPPPPPPPPk",
  "kppppppppppppppk",
  "kppppppppppppppk",
  "kppppppppppppppk",
  "kppppppppppppppk",
  "kppppppppppppppk",
  "kppppppppppppppk",
  "kpppppppppppppdk",
  "kddddddddddddddk",
  ".kkkkkkkkkkkkkk.",
  "................",
  "................",
]

const FOLDER_OPEN = [
  "................",
  ".kkkkk..........",
  "kPPPPPk.........",
  "kpppppkkkkkkkkk.",
  "kpwwwwwwwwwwwwpk",
  "kpwggggggggggwpk",
  "kkkkkkkkkkkkkkkk",
  "kPPPPPPPPPPPPPk.",
  "kppppppppppppPk.",
  ".kpppppppppppppk",
  ".kppppppppppppdk",
  ".kddddddddddddk.",
  "..kkkkkkkkkkkk..",
  "................",
  "................",
  "................",
]

const FILE = [
  "..kkkkkkkkk.....",
  "..kwwwwwwwkk....",
  "..kwwwwwwwkwk...",
  "..kwggggwwkkkk..",
  "..kwwwwwwwwwwk..",
  "..kwggggggggwk..",
  "..kwwwwwwwwwwk..",
  "..kwggggggggwk..",
  "..kwwwwwwwwwwk..",
  "..kwgggggwwwwk..",
  "..kwwwwwwwwwwk..",
  "..kwmmmmmmmmwk..",
  "..kwwwwwwwwwwk..",
  "..kkkkkkkkkkkk..",
  "................",
  "................",
]

const PDF = [
  "..kkkkkkkkk.....",
  "..kwwwwwwwkk....",
  "..kwwwwwwwkwk...",
  "..kwwwwwwwkkkk..",
  "..kwggggggggwk..",
  "..kwwwwwwwwwwk..",
  "..kwggggggggwk..",
  "..kwwwwwwwwwwk..",
  ".kppppppppppk...",
  ".kpwwpwwpwwpk...",
  ".kpwppwpwpppk...",
  ".kppppppppppk...",
  "..kwwwwwwwwwwk..",
  "..kkkkkkkkkkkk..",
  "................",
  "................",
]

const BRIEFCASE = [
  "................",
  ".....kkkkkk.....",
  ".....k....k.....",
  ".kkkkkkkkkkkkkk.",
  "kvvvvvvvvvvvvvvk",
  "kvllllllllllllvk",
  "kvvvvvvvvvvvvvvk",
  "kvvvvvkaakvvvvvk",
  "kvvvvvkaakvvvvvk",
  "kvvvvvvvvvvvvvvk",
  "kvvvvvvvvvvvvvvk",
  ".kkkkkkkkkkkkkk.",
  "................",
  "................",
  "................",
  "................",
]

const MAIL = [
  "................",
  "................",
  ".kkkkkkkkkkkkkk.",
  ".kwkwwwwwwwwkwk.",
  ".kwwkwwwwwwkwwk.",
  ".kwwwkwwwwkwwwk.",
  ".kwwwwkkkkwwwwk.",
  ".kwwwwwwwwwwwwk.",
  ".kwwwwwwwwwwwwk.",
  ".kwwwwwwwwwwwwk.",
  ".kkkkkkkkkkkkkk.",
  "................",
  "................",
  "................",
  "................",
  "................",
]

const TERMINAL = [
  "................",
  "kkkkkkkkkkkkkkkk",
  "kgggggggggggggpk",
  "kkkkkkkkkkkkkkkk",
  "kvvvvvvvvvvvvvvk",
  "kvmvvvvvvvvvvvvk",
  "kvvmvvvvvvvvvvvk",
  "kvvvmvvvvvvvvvvk",
  "kvvmvvvvvvvvvvvk",
  "kvmvvvmmmmvvvvvk",
  "kvvvvvvvvvvvvvvk",
  "kvvvvvvvvvvvvvvk",
  "kkkkkkkkkkkkkkkk",
  "................",
  "................",
  "................",
]

export const FolderIcon = ({ open, size }: { open?: boolean; size?: number }) => <Pixels rows={open ? FOLDER_OPEN : FOLDER} size={size} />
export const FileIcon = ({ size }: { size?: number }) => <Pixels rows={FILE} size={size} />
export const PdfIcon = ({ size }: { size?: number }) => <Pixels rows={PDF} size={size} />
export const JobIcon = ({ size }: { size?: number }) => <Pixels rows={BRIEFCASE} size={size} />
export const MailIcon = ({ size }: { size?: number }) => <Pixels rows={MAIL} size={size} />
export const TerminalIcon = ({ size }: { size?: number }) => <Pixels rows={TERMINAL} size={size} />

// ---------- one icon per project (12x12) and brand marks ----------

const PROJECT_ICONS: Record<string, string[]> = {
  // database cylinder
  FlashKV: [
    "..kkkkkkkk..",
    ".kwwwwwwwwk.",
    "kwwwwwwwwwwk",
    "kkwwwwwwwwkk",
    "kmkkkkkkkkmk",
    "kmmmmmmmmmmk",
    "kkmmmmmmmmkk",
    "kgkkkkkkkkgk",
    "kggggggggggk",
    "kkggggggggkk",
    ".kkkkkkkkkk.",
    "............",
  ],
  // jobs queued toward a worker
  RelayQ: [
    "............",
    "............",
    "kkkk.kkkk...",
    "kPPk.kPPk...",
    "kPPk.kPPk.k.",
    "kkkk.kkkk.kk",
    "..........ka",
    "kkkk.kkkk.kk",
    "kmmk.kmmk.k.",
    "kmmk.kmmk...",
    "kkkk.kkkk...",
    "............",
  ],
  // magnifier over a page
  RecallDB: [
    "kkkkkkk.....",
    "kwwwwwk.....",
    "kwggwkkkk...",
    "kwwwkmmmmk..",
    "kwggkmwwmk..",
    "kwwwkmwwmk..",
    "kwggkmmmmk..",
    "kwwwwkkkkk..",
    "kkkkkkk.kk..",
    ".........kk.",
    "..........kk",
    "...........k",
  ],
  // replay arrow around a cursor
  AgentForge: [
    "....kkkk....",
    "..kkPPPPkk..",
    ".kPk....kPk.",
    ".kk......kPk",
    "kPk.k.....kk",
    "kPk.kk......",
    "kPk.kwk..kkk",
    ".kk.kwwk.kPk",
    ".kPkkwkk.kPk",
    "..kk.kk.kPk.",
    "...kkPPPPk..",
    ".....kkkk...",
  ],
  // nodes and edges of a route graph
  RouteX: [
    "kkk.........",
    "kPk.........",
    "kkkk........",
    "...kk...kkk.",
    "....kkkkkmk.",
    ".....k..kkk.",
    ".....k...k..",
    "....kkk..k..",
    "....kgkkkk..",
    "....kkk..kk.",
    "..........kk",
    "..........kk",
  ],
  // camera lens
  VisionEdge: [
    "............",
    "...kkk......",
    "kkkkkkkkkkkk",
    "kwwwkkkkwwwk",
    "kwwkmmmmkwwk",
    "kwkmmkkmmkwk",
    "kwkmkggkmkwk",
    "kwkmmkkmmkwk",
    "kwwkmmmmkwwk",
    "kwwwkkkkwwwk",
    "kkkkkkkkkkkk",
    "............",
  ],
  // browser window with a cursor
  "Computer-Use Automation System": [
    "kkkkkkkkkkkk",
    "kpwpwpkkkkkk",
    "kkkkkkkkkkkk",
    "kwwwwwwwwwwk",
    "kwggggwwwwwk",
    "kwwwwwkwwwwk",
    "kwggggkkwwwk",
    "kwwwwwkwkwwk",
    "kwgggwkwwkwk",
    "kwwwwwkkkkwk",
    "kwwwwwwwwwwk",
    "kkkkkkkkkkkk",
  ],
  // chat bubbles
  SentiMind: [
    "............",
    ".kkkkkkkk...",
    "kPPPPPPPPk..",
    "kPkkPkkPPk..",
    "kPPPPPPPPk..",
    ".kkPkkkkk...",
    "...kk.kkkkk.",
    "....kmmmmmmk",
    "....kmkkmkmk",
    "....kmmmmmmk",
    ".....kkkkmk.",
    ".........k..",
  ],
  // checklist
  "AI Task Assistant": [
    "..kkkkkkkk..",
    ".kwwwwwwwwk.",
    ".kmkwggggwk.",
    ".kkmwwwwwwk.",
    ".kwwwwwwwwk.",
    ".kmkwggggwk.",
    ".kkmwwwwwwk.",
    ".kwwwwwwwwk.",
    ".kkkwggggwk.",
    ".kwkwwwwwwk.",
    ".kwwwwwwwwk.",
    "..kkkkkkkk..",
  ],
  // lab flask
  "Sandbagging Model Organism": [
    "...kkkkkk...",
    "....kwwk....",
    "....kwwk....",
    "....kwwk....",
    "...kwwwwk...",
    "..kwwwwwwk..",
    ".kwmmmmmmwk.",
    ".kmmMmmmmmk.",
    "kmmmmmMmmmmk",
    "kmMmmmmmmMmk",
    "kmmmmmmmmmmk",
    ".kkkkkkkkkk.",
  ],
  // airplane
  FlightRoute: [
    ".....kk.....",
    ".....kPk....",
    ".....kPk....",
    "..kkkkPkkkk.",
    ".kPPPPPPPPPk",
    "..kkkkPkkkk.",
    ".....kPk....",
    ".....kPk....",
    "....kkPkk...",
    "...kPPPPPk..",
    "....kkkkk...",
    "............",
  ],
  // burger
  "Food Delivery Platform": [
    "............",
    "...kkkkkk...",
    "..kaaaaaak..",
    ".kawaawaaak.",
    ".kaaaaaaaak.",
    ".kkkkkkkkkk.",
    ".kmmmmmmmmk.",
    ".kddddddddk.",
    ".kkkkkkkkkk.",
    ".kaaaaaaaak.",
    "..kkkkkkkk..",
    "............",
  ],
  // microphone
  StoryTelling: [
    "....kkkk....",
    "...kllllk...",
    "...klkklk...",
    "...kllllk...",
    "...klkklk...",
    ".k.kllllk.k.",
    ".k..kkkk..k.",
    "..k......k..",
    "...kkkkkk...",
    ".....kk.....",
    "...kkkkkk...",
    "............",
  ],
}

export const ProjectIcon = ({ name, size = 56 }: { name: string; size?: number }) => {
  const rows = PROJECT_ICONS[name]
  return rows ? <Pixels rows={rows} size={size} /> : <FileIcon size={size} />
}

const LINKEDIN = [
  "kkkkkkkkkkkk",
  "kppppppppppk",
  "kpwwpppppppk",
  "kpwwpppppppk",
  "kppppppppppk",
  "kpwwpwwwwppk",
  "kpwwpwwpwwpk",
  "kpwwpwwpwwpk",
  "kpwwpwwpwwpk",
  "kpwwpwwpwwpk",
  "kppppppppppk",
  "kkkkkkkkkkkk",
]
const GITHUB_MARK = [
  "...kkkkkk...",
  ".kkwwwwwwkk.",
  ".kwkwwwwkwk.",
  "kwwkkkkkkwwk",
  "kwkkkkkkkkwk",
  "kwkwkkkkwkwk",
  "kwkkkkkkkkwk",
  "kwwkkkkkkwwk",
  ".kwwwkkwwwk.",
  ".kkkwkkwkkk.",
  "...kwkkwk...",
  "....kkkk....",
]
export const LinkedInIcon = ({ size = 24 }: { size?: number }) => <Pixels rows={LINKEDIN} size={size} />
export const GitHubIcon = ({ size = 24 }: { size?: number }) => <Pixels rows={GITHUB_MARK} size={size} />
