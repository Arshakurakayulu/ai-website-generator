const express = require("express");
const mongoose = require("mongoose");

const app = express();

app.use(express.urlencoded({ extended: true }));
app.use(express.static("public"));

mongoose.connect("mongodb://127.0.0.1:27017/loginDB")
  .then(() => {
    console.log("MongoDB Connected");
  })
  .catch((err) => {
    console.log(err);
  });

const userSchema = new mongoose.Schema({
  email: String,
  password: String
});

const User = mongoose.model("User", userSchema);

app.get("/", (req, res) => {
  res.send("Server is running");
});

app.post("/login", (req, res) => {
  const email = req.body.email;
  const password = req.body.password;

  const newUser = new User({
    email: email,
    password: password
  });

  newUser.save()
    .then(() => {
      res.send("Data saved to MongoDB");
    })
    .catch(() => {
      res.send("Error saving data");
    });
});

app.listen(3000, () => {
  console.log("Server running on http://localhost:3000");
});
