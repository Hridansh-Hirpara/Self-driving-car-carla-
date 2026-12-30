#import glob
#import os
#import sys
#import argparse
import random
#import time
try:
    sys.path.append(glob.glob('../carla/dist/carla-*%d.%d-%s.egg' % (
        sys.version_info.major,
        sys.version_info.minor,
        'win-amd64' if os.name == 'nt' else 'linux-x86_64'))[0])
except IndexError:
    pass

#import carla
#create a list name actor_list
def main(arg):
     matrix_data = np.array(data.raw_data)
     reshape_data = matrix_data.reshape((IM_HEIGHT, IM_WIDTH, 4))
     live_data = reshape_data[:, :, :3]
     cv2.imshow("", live_data)
     cv2.waitKey(1)
     return
    """Main function of the script"""
    #python script for host and port declaration and put in client variable
    #Time to wait for screen
    #Define get_world() method and save in world variable

    #define try
    try:
        client = carla.Client('127.0.0.1', 2000)
        client.set_timeout(2.0)
        world = client.get_world()
        get_blueprint_of_world = world.get_blueprint_library()
        car_model = get_blueprint_of_world.filter('model3')[0]
        spawn_point = random.choice(world.get_map().get_spawn_points())
        vehicle = world.spawn_actor(vehicle_bp, vehicle_transform) #call vehicle with variable name dropped_vehicle
        vehicle.set_autopilot() #set vehicle as autopilot

        spectator_transform = carla.Transform(vehicle_transform.location, vehicle_transform.rotation)
        spectator_transform.location += vehicle_transform.get_forward_vector() * 20
        spectator_transform.rotation.yaw += 180
        spectator = world.get_spectator()
        spectator.set_transform(spectator_transform)
        vehicle.set_transform(spawn_point)
        actor_list.append(dropped_vehicle)

        camera_sensor = get_blueprint_of_world.find('sensor.camera.rgb')
        camera_sensor.set_attribute('image_size_x', f'{IM_WIDTH}')
        camera_sensor.set_attribute('image_size_y', f'{IM_HEIGHT}')
        camera_sensor.set_attribute('fov', '110')
        sensor_camera_spawn_points = carla.Transform(carla.Location(x=2.5, z=0.7))
        sensor = world.spawn_actor(camera_sensor, spawn_point, attach_to = dropped_vehicle)
        actor_list.append(sensor)
        sensor.listen(image)
        time.sleep(1000)
    finally:
        print('destroying actors')
        for actor in actor_list:
            actor.destroy()
        print('done')