import org.openqa.selenium.WebDriver;
import org.testng.Assert;
import org.testng.annotations.AfterTest;
import org.testng.annotations.BeforeTest;
import org.testng.annotations.Test;

public class test {

    //WebDriver driver;
    Base base;

    @BeforeTest
    public void launch(){
        base= new Base();
        base.openBrowser();
    }

    @AfterTest
    public void close(){
        base.closeBrowser();
    }

    @Test
    public void verifyTitle(){
        String ActualTitle = base.gettitle();
        Assert.assertEquals(ActualTitle,"Automation Exercise");
    }
}
