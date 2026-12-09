const express = require("express");
const Database = require("better-sqlite3");
const path = require("path");

const app = express();
const db = new Database(path.join(__dirname, "data", "gridiron_undefeated.db"));
// Create the roster table if it doesn't exist
db.exec(`
    CREATE TABLE IF NOT EXISTS roster_selections (
        roster_slot TEXT PRIMARY KEY,
        player_id TEXT NOT NULL,
        player_name TEXT NOT NULL,
        primary_position TEXT
    )
`);

app.use(express.json());

// Get players from the database
app.get("/api/players", (req, res) => {
  const search = req.query.search || "";
  const position = req.query.position || "All";

  let sql = `
        SELECT player_id, player_name, primary_position
        FROM player_primary_positions
        WHERE player_name LIKE ?
    `;

  const params = [`%${search}%`];

  if (position !== "All") {
    sql += " AND primary_position = ?";
    params.push(position);
  }

  sql += " ORDER BY player_name LIMIT 100";

  try {
    const players = db.prepare(sql).all(...params);
    res.json(players);
  } catch (error) {
    res.status(500).json({ error: "Unable to retrieve players." });
  }
});

// Get the current roster
app.get("/api/roster", (req, res) => {
  const roster = db
    .prepare(
      `
        SELECT * FROM roster_selections
        ORDER BY roster_slot
    `,
    )
    .all();

  res.json(roster);
});

// Add or replace a player in a roster slot
app.post("/api/roster", (req, res) => {
  const { roster_slot, player_id } = req.body;

  const validSlots = [
    "QB",
    "RB",
    "WR1",
    "WR2",
    "TE",
    "O-Line",
    "D-Line",
    "LB",
    "CB1",
    "CB2",
    "S1",
    "S2",
  ];

  if (!validSlots.includes(roster_slot) || !player_id) {
    return res.status(400).json({
      error: "Invalid roster position or player.",
    });
  }

  const player = db
    .prepare(
      `
        SELECT player_id, player_name, primary_position
        FROM player_primary_positions
        WHERE player_id = ?
    `,
    )
    .get(String(player_id));

  if (!player) {
    return res.status(404).json({
      error: "Player not found.",
    });
  }

  db.prepare(
    `
        INSERT INTO roster_selections
        (roster_slot, player_id, player_name, primary_position)
        VALUES (?, ?, ?, ?)
        ON CONFLICT(roster_slot) DO UPDATE SET
            player_id = excluded.player_id,
            player_name = excluded.player_name,
            primary_position = excluded.primary_position
    `,
  ).run(
    roster_slot,
    String(player.player_id),
    player.player_name,
    player.primary_position,
  );

  res.json({
    message: "Player added to roster.",
    player: player,
  });
});

// Update a player in an existing roster slot
app.put("/api/roster/:slot", (req, res) => {
  const { player_id } = req.body;
  const rosterSlot = req.params.slot;

  if (!player_id) {
    return res.status(400).json({
      error: "Player ID is required.",
    });
  }

  const player = db
    .prepare(
      `
        SELECT player_id, player_name, primary_position
        FROM player_primary_positions
        WHERE player_id = ?
    `,
    )
    .get(String(player_id));

  if (!player) {
    return res.status(404).json({
      error: "Player not found.",
    });
  }

  const result = db
    .prepare(
      `
        UPDATE roster_selections
        SET player_id = ?, player_name = ?, primary_position = ?
        WHERE roster_slot = ?
    `,
    )
    .run(
      String(player.player_id),
      player.player_name,
      player.primary_position,
      rosterSlot,
    );

  if (result.changes === 0) {
    return res.status(404).json({
      error: "Roster slot not found.",
    });
  }

  res.json({
    message: "Roster player updated.",
    player: player,
  });
});
// Remove a player from a roster slot
app.delete("/api/roster/:slot", (req, res) => {
  const result = db
    .prepare(
      `
        DELETE FROM roster_selections
        WHERE roster_slot = ?
    `,
    )
    .run(req.params.slot);

  if (result.changes === 0) {
    return res.status(404).json({
      error: "Roster slot is empty.",
    });
  }

  res.json({ message: "Player removed from roster." });
});
app.listen(3000, () => {
  console.log("Server running at http://localhost:3000");
});
