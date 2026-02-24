import requests
import subprocess


def get_weather_data(city):

        api_key  = ''

        base_url = f'http://api.weatherapi.com/v1/current.json?key={api_key}&q={city}'

        # print(base_url)

        response = requests.get(base_url)

        # print(response)

        data = response.json()

        # print(data)


        if 'error' not in data:

            weather = data['current']['condition']['text']

            # print(weather)

            temp_c = data['current']['temp_c']

            # print(temp_c)

            print(f'Weather in {city}: {weather}, Temperature: {temp_c} C')
            
            if 'Heavy rain' in weather:  #Sunny

                print('Weather condition is heavy rain. scale the number of pods in EKS')
                
                scale_eks_pods_using_kubectl(
                        namespace='sample',
                        deployment_name='sample',
                        replicas=3
                    )
            else:
                
                print("Weather condition is not heavy rain. No scaling action required.")
        else:

            print(f"Error fetching data for {city}: {data['error']['message']}")


def scale_eks_pods_using_kubectl(namespace, deployment_name, replicas):

    """Scales a Kubernetes deployment using kubectl."""

    try:
       subprocess.run(["kubectl", "scale", f"--namespace={namespace}", f"deployment/{deployment_name}", f"--replicas={replicas}"], check=True) 
       print(f'Scaled the deployment {deployment_name} to {replicas} pods.')
       
    except subprocess.CalledProcessError as e:
        print(f"An error occurred while scaling the deployment: {e}")
  

get_weather_data('Chennai')


