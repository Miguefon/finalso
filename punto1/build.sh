aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin 504639758587.dkr.ecr.us-east-1.amazonaws.com

docker build --platform linux/amd64 --provenance=false -t dockerfinal2 .

docker tag dockerfinal2:latest 504639758587.dkr.ecr.us-east-1.amazonaws.com/dockerfinal2:latest

docker push 504639758587.dkr.ecr.us-east-1.amazonaws.com/dockerfinal2:latest