import React, { useState } from 'react';
import axios from 'axios';

function ReportForm() {
  const [title, setTitle] = useState('');
  const [description, setDescription] = useState('');

  const submitReport = async (e) => {
    e.preventDefault();
    await axios.post('http://127.0.0.1:8000/reports/', { title, description });
    setTitle('');
    setDescription('');
  };

  return (
    <form onSubmit={submitReport} className='bg-white p-4 rounded-lg shadow mb-6'>
      <h2 className='text-xl font-semibold mb-4'>Submit New Report</h2>
      <input type='text' placeholder='Title' className='border p-2 w-full mb-2' value={title} onChange={(e) => setTitle(e.target.value)} />
      <textarea placeholder='Description' className='border p-2 w-full mb-2' value={description} onChange={(e) => setDescription(e.target.value)}></textarea>
      <button className='bg-blue-600 text-white px-4 py-2 rounded'>Submit</button>
    </form>
  );
}

export default ReportForm;
