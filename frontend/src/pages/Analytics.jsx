import { useNavigate } from "react-router-dom"

function Analytics(){

const navigate = useNavigate()

return(

<div style={{
padding:"30px"
}}>

<button onClick={()=>navigate("/")}>
Back To Home
</button>

<h1>MGRK Analytics Dashboard</h1>

<div style={{
display:"flex",
gap:"20px",
marginTop:"30px"
}}>

<div style={card}>
<h2>2000+</h2>
<p>Students</p>
</div>

<div style={card}>
<h2>10K+</h2>
<p>Marks Records</p>
</div>

<div style={card}>
<h2>RL</h2>
<p>Autoscaling</p>
</div>

</div>

</div>
)
}

const card = {

background:"white",
padding:"25px",
borderRadius:"12px",
width:"200px"
}

export default Analytics