import { useEffect, useState } from "react";
import {
  Container, Paper, Typography, TextField, Button, Stack,
  Table, TableHead, TableRow, TableCell, TableBody, IconButton, Alert
} from "@mui/material";
import EditIcon from "@mui/icons-material/Edit";
import DeleteIcon from "@mui/icons-material/Delete";

import { type Tables, listTablesApi, createTableApi, updateTableApi, deleteTableApi } from "../api/tables.api";

export default function AdminTablesPage() {
  const [items, setItems] = useState<Tables[]>([]);
  const [name, setName] = useState("");
  const [capacity, setCapacity] = useState<number>(0);
  const [editId, setEditId] = useState<number | null>(null);
  const [error, setError] = useState("");

  const load = async () => {
    try {
      setError("");
      const data = await listTablesApi();
      setItems(data.results); // DRF paginado
    } catch {
      setError("No se pudo cargar Tables. ¿Login? ¿Token admin?");
    }
  };

  useEffect(() => { load(); }, []);

  const save = async () => {
    try {
      setError("");
      if (!name.trim()) return setError("name requerido");

      if (editId) await updateTableApi(editId, name.trim(), capacity);
      else await createTableApi(name.trim(), capacity);

      setName("");
      setCapacity(0);
      setEditId(null);
      await load();
    } catch {
      setError("No se pudo guardar Table. ¿Token admin?");
    }
  };

  const startEdit = (m: Tables) => {
    setEditId(m.id);
    setName(m.name);
    setCapacity(m.capacity)
  };

  const remove = async (id: number) => {
    try {
      setError("");
      await deleteTableApi(id);
      await load();
    } catch {
      setError("No se pudo eliminar Table. ¿Vehículos asociados? ¿Token admin?");
    }
  };

  return (
    <Container sx={{ mt: 3 }}>
      <Paper sx={{ p: 3 }}>
        <Typography variant="h5" sx={{ mb: 2 }}>Admin Tables (Privado)</Typography>

        {error && <Alert severity="error" sx={{ mb: 2 }}>{error}</Alert>}

        <Stack direction={{ xs: "column", sm: "row" }} spacing={2} sx={{ mb: 2 }}>
          <TextField label="name table" value={name} onChange={(e) => setName(e.target.value)} fullWidth />
          <TextField label="capacity" value={capacity} onChange={(e) => setCapacity(Number(e.target.value))} />
          <Button variant="contained" onClick={save}>{editId ? "Actualizar" : "Crear"}</Button>
          <Button variant="outlined" onClick={() => { setName(""); setEditId(null); }}>Limpiar</Button>
          <Button variant="outlined" onClick={load}>Refrescar</Button>
        </Stack>

        <Table size="small">
          <TableHead>
            <TableRow>
              <TableCell>ID</TableCell>
              <TableCell>name</TableCell>
              <TableCell align="right">Acciones</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {items.map((m) => (
              <TableRow key={m.id}>
                <TableCell>{m.id}</TableCell>
                <TableCell>{m.name}</TableCell>
                <TableCell align="right">
                  <IconButton onClick={() => startEdit(m)}><EditIcon /></IconButton>
                  <IconButton onClick={() => remove(m.id)}><DeleteIcon /></IconButton>
                </TableCell>
              </TableRow>
            ))}
          </TableBody>
        </Table>
      </Paper>
    </Container>
  );
}