import org.openqa.selenium.WebDriver;
import org.openqa.selenium.chrome.ChromeDriver;

public class Base {

    WebDriver driver;

    /*public Base(WebDriver driver){
        this.driver=driver;
    }*/

    public void openBrowser(){
        driver = new ChromeDriver();
        driver.manage().window().maximize();
        driver.get("https://automationexercise.com/");
    }

    public String  gettitle(){
        return driver.getTitle();
    }

    public void closeBrowser(){
        driver.quit();
    }
}
