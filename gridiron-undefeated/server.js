const express = require("express");
const Database = require("better-sqlite3");
const path = require("path");

const app = express();
const db = new Database(path.join(__dirname, "data", "gridiron_undefeated.db"));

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

app.listen(3000, () => {
  console.log("Server running at http://localhost:3000");
});
