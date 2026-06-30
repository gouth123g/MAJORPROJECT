import { useNavigate } from "react-router-dom"

function Home(){

  const navigate = useNavigate()

  return(

    <div style={styles.body}>

      <header style={styles.header}>

        <div>

          <h1>MGRK College of Engineering</h1>

          <p>
            Autonomous Engineering Institution
          </p>

        </div>

      </header>

      <div style={styles.container}>

        <div style={styles.buttons}>

          <button
          style={styles.button}
          onClick={()=>navigate("/results")}
          >
            Results
          </button>

          <button
          style={styles.button}
          onClick={()=>navigate("/branch")}
          >
            Branch Rankings
          </button>

          <button
          style={styles.button}
          onClick={()=>navigate("/analytics")}
          >
            Analytics
          </button>

        </div>

        <div style={styles.card}>

          <h2>Latest Announcements</h2>

          <p>
            5th Semester Results Released for CSE & ISE
          </p>

          <p>
            3rd Semester Internal Marks Uploaded
          </p>

          <p>
            Revaluation Portal Open Until 20 May 2026
          </p>

        </div>

        <div style={styles.card}>

          <h2>About MGRK College</h2>

          <p>
            MGRK College is an autonomous engineering
            institution focused on innovation,
            research and cloud computing technologies.
          </p>

        </div>

        <div style={styles.images}>

          <img
          src="https://images.unsplash.com/photo-1562774053-701939374585"
          style={styles.image}
          />

          <img
          src="https://images.unsplash.com/photo-1523050854058-8df90110c9f1"
          style={styles.image}
          />

        </div>

      </div>

    </div>
  )
}

const styles = {

body:{
background:"#eef2ff",
minHeight:"100vh",
fontFamily:"Arial"
},

header:{
background:"#1e3a8a",
color:"white",
padding:"25px"
},

container:{
width:"90%",
margin:"auto",
marginTop:"30px"
},

buttons:{
display:"flex",
gap:"15px",
marginBottom:"25px"
},

button:{
padding:"14px 22px",
border:"none",
borderRadius:"10px",
background:"#2563eb",
color:"white",
fontWeight:"bold",
cursor:"pointer"
},

card:{
background:"white",
padding:"20px",
marginTop:"20px",
borderRadius:"12px",
boxShadow:"0px 5px 15px rgba(0,0,0,0.08)"
},

images:{
display:"flex",
gap:"20px",
marginTop:"25px"
},

image:{
width:"48%",
height:"300px",
objectFit:"cover",
borderRadius:"12px"
}
}

export default Home