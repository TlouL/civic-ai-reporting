import React, { useEffect, useState } from 'react';
import axios from 'axios';

function ReportList() {
  const [reports, setReports] = useState([]);

  useEffect(() => {
    fetchReports();
  }, []);

  const fetchReports = async () => {
    const res = await axios.get('http://127.0.0.1:8000/reports/');
    setReports(res.data);
  };

  return (
    <div>
      <h2 className='text-xl font-semibold mb-4'>Submitted Reports</h2>
      <div className='space-y-4'>
        {reports.map((r) => (
          <div key={r.id} className='bg-white p-4 rounded shadow'>
            <h3 className='font-bold'>{r.title}</h3>
            <p>{r.description}</p>
            <p className='text-sm text-gray-600'>Category: {r.category}</p>
            <p className='text-sm text-gray-800'>AI Analysis: {r.ai_analysis}</p>
          </div>
        ))}
      </div>
    </div>
  );
}

export default ReportList;
