import {useEffect,useState} from "react";
export default function Dashboard(){const [d,setD]=useState<any>(null);useEffect(()=>{fetch("http://localhost:8000/headcount/summary").then(r=>r.json()).then(setD)},[]);return <div className='p-6'><h2 className='text-xl font-semibold mb-3'>Dashboard</h2><pre className='bg-slate-50 border p-4 rounded'>{JSON.stringify(d,null,2)}</pre></div>}
