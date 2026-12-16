package com.chennai.ride;public class BikeRide extends Ride {public BikeRide(String p,String d){super(p,d);}@Override public double calculateFare(double km){return 25+km*8;}}
