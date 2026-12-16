package com.chennai.ride;
public abstract class Ride {private final String pickup;private final String drop;protected Ride(String pickup,String drop){this.pickup=pickup;this.drop=drop;}public String getPickup(){return pickup;}public String getDrop(){return drop;}public abstract double calculateFare(double km);public String getRideType(){return getClass().getSimpleName();}}
