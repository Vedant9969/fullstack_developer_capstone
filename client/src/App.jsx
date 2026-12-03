import React,{useEffect,useState} from 'react'
const API='http://127.0.0.1:8000/api'
export default function App(){
 const [dealers,setDealers]=useState([]),[state,setState]=useState(''),[user,setUser]=useState(''),[message,setMessage]=useState('')
 const [username,setUsername]=useState(''),[password,setPassword]=useState(''),[selected,setSelected]=useState(null),[reviews,setReviews]=useState([])
 const [review,setReview]=useState(''),[rating,setRating]=useState(5)
 async function load(){let r=await fetch(`${API}/dealers/${state?`?state=${encodeURIComponent(state)}`:''}`);setDealers(await r.json())}
 useEffect(()=>{load()},[state])
 async function login(e){e.preventDefault();let r=await fetch(`${API}/login/`,{method:'POST',credentials:'include',headers:{'Content-Type':'application/json'},body:JSON.stringify({username,password})});let d=await r.json();setMessage(d.message||d.error);if(r.ok)setUser(d.username)}
 async function logout(){let r=await fetch(`${API}/logout/`,{method:'POST',credentials:'include'});setMessage(r.ok?'Logged out':'Logout failed');setUser('')}
 async function showDealer(d){setSelected(d);let r=await fetch(`${API}/dealers/${d.id}/reviews/`);setReviews(await r.json())}
 async function postReview(e){e.preventDefault();let r=await fetch(`${API}/reviews/`,{method:'POST',credentials:'include',headers:{'Content-Type':'application/json'},body:JSON.stringify({dealer:selected.id,rating,text:review})});let d=await r.json();setMessage(r.ok?'Review posted':JSON.stringify(d));if(r.ok){setReview('');showDealer(selected)}}
 return <div><header><div><h1>Cars Dealership</h1><p>Find a dealership. Share your experience.</p></div><span>{user?`Logged in as ${user}`:'Not logged in'}</span></header><main>
 <section className="panel"><h2>{user?'Account':'Login'}</h2>{!user?<form onSubmit={login}><input placeholder="Username" value={username} onChange={e=>setUsername(e.target.value)}/><input type="password" placeholder="Password" value={password} onChange={e=>setPassword(e.target.value)}/><button>Login</button><small>Demo: demo / DemoPass123!</small></form>:<button onClick={logout}>Logout</button>}{message&&<p>{message}</p>}</section>
 <section><div className="toolbar"><h2>Dealerships</h2><select value={state} onChange={e=>setState(e.target.value)}><option value="">All states</option><option>Kansas</option><option>Illinois</option></select></div><div className="grid">{dealers.map(d=><article className="card" key={d.id}><h3>{d.name}</h3><p>{d.city}, {d.state}</p><p>{d.address}</p><button onClick={()=>showDealer(d)}>View reviews</button></article>)}</div></section>
 {selected&&<section className="panel"><h2>{selected.name} – Reviews</h2><p>{selected.address}</p>{reviews.map(r=><blockquote key={r.id}><b>{r.username}</b> · {r.rating}/5<p>{r.text}</p></blockquote>)}{user?<form onSubmit={postReview}><h3>Post a review</h3><select value={rating} onChange={e=>setRating(Number(e.target.value))}>{[5,4,3,2,1].map(n=><option key={n} value={n}>{n}/5</option>)}</select><textarea required value={review} onChange={e=>setReview(e.target.value)} placeholder="Share your experience"/><button>Submit review</button></form>:<p>Log in to post a review.</p>}</section>}
 <footer><a href="http://127.0.0.1:8000/admin/">Admin</a> · API: <code>/api/dealers/</code></footer></main></div>
}
