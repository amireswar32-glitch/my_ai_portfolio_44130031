package com.chennai.ride;public class AutoRide extends Ride {public AutoRide(String p,String d){super(p,d);}@Override public double calculateFare(double km){return 35+km*11;}}
