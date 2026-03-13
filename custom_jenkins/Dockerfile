# custom_jenkins\Dockerfile

# we are setting up Jenkins, 
# which is the CI/CD (Continuous Integration/Continuous Deployment) tool for our project. 
# We are using a "Docker-in-Docker" setup, which means Jenkins will run inside a container 
# and will also be able to manage other Docker containers.

# Use the Jenkins image as the base image
FROM jenkins/jenkins:lts-jdk11
# Switch to root user to install dependencies
USER root

# Install Docker client
RUN apt-get update && apt-get install -y docker.io && rm -rf /var/lib/apt/lists/*

# Add Jenkins user to docker group
RUN groupadd -g 999 docker || true && \
    usermod -aG docker jenkins

# Create Docker directory and set proper permissions
RUN mkdir -p /var/lib/docker && \
    chown -R jenkins:jenkins /var/lib/docker

# Switch back to Jenkins user
USER jenkins
