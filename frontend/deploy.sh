echo "SWitching to branch main"
git checkout main 

echo "Building app..."
npm run build

echo "Deploying files to server..."
scp -r build/* root@91.186.196.97:/var/www/91.186.196.97/

echo "Done!"