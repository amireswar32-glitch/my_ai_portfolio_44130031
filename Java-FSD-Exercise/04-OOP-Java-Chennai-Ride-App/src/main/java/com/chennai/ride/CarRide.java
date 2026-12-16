package com.chennai.ride;public class CarRide extends Ride {public CarRide(String p,String d){super(p,d);}@Override public double calculateFare(double km){return 50+km*14;}}
