package src;

import java.net.HttpURLConnection;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.net.http.HttpResponse.BodyHandlers;

public class cryptoAPI {

    /*
    Write a simple program to call the Binance public API and get the current average quoteQty for BTCUSDT trades.
    Poll the API and calculate the data every 3 seconds.

    1. Documentation for the Binance API: https://developers.binance.com/docs/binance-spot-api-docs/rest-api/market-data-endpoints#recent-trades-list
    2. The API host is https://api4.binance.com
    3. The endpoint is '/api/v3/trades'
    4. The symbol to get the data for is 'BTCUSDT'
    5. Schedule this to run every 3 seconds
    */

    public static void executeString(){
        HttpURLConnection connection = null;

        try{
        while (true) {
    Thread.sleep(3000);
    //Create connection
    HttpClient client = HttpClient.newHttpClient();
    HttpRequest request = HttpRequest.newBuilder()
      .uri(URI.create("https://api4.binance.com/api/v3/trades?symbol=BTCUSDT&limit=1"))
      .build();
    client.sendAsync(request, BodyHandlers.ofString())
      .thenApply(HttpResponse::body)
      .thenAccept(System.out::println)
      .join();
        }
    }catch(Exception e){

    }finally{

    }
    }

    public static void main(String[] args) {
        executeString();
    }
    
}
