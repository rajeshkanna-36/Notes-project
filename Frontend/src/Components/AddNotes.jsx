import { useState } from "react";
import axios from "axios"

function AddNotes() {
  const [notesNo, setnotesNo] = useState(0);
  const [notes, setnotes] = useState("");

  async function addnotes() {
    try {
      const response = await axios.post(
        "http://127.0.0.1:8000/addnotes",
        {
          id: notesNo,
          notes: notes,
        }
      );

      alert(response.data.message);
    } catch (error) {
      console.log(error);
      alert("Error adding notes");
    }
    
  }

  return (
    <div className="flex flex-col w-90 h-125 border border-white/50 rounded-2xl items-center text-white p-6 gap-6">
      <h1 className="text-2xl font-bold">Add Notes</h1>
      <h2>ID</h2>
      <input
        className="h-10 w-64 border border-white/50 rounded-xl px-3 bg-transparent"
        type="number"
        value={notesNo}
        onChange={(event) => setnotesNo(event.target.value)}
        placeholder="Id"
      />

      <h2>Add Notes</h2>
      <textarea
        className="h-40 w-64 border border-white/50 rounded-xl p-3 bg-transparent resize-none"
        value={notes}
        onChange={(event) => setnotes(event.target.value)}
        placeholder="Add notes"
      />

      <button className="bg-white w-17 h-9 text-black" onClick={addnotes}>
        Submit
      </button>
    </div>
  );
}

export default AddNotes;   