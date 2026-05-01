import { Routes, Route } from "react-router-dom";import Layout from "./components/Layout";import Dashboard from "./pages/Dashboard";
const p=["Employees","Departments","Roles","Skills","Attrition","HiringPriorities","Budget","Scenarios","Advisor","Reports","Settings"];
export default function App(){return <Layout><Routes><Route path='/' element={<Dashboard/>}/>{p.map(n=><Route key={n} path={`/${n.toLowerCase()}`} element={<div className='p-6'>{n}</div>}/>)}</Routes></Layout>}
