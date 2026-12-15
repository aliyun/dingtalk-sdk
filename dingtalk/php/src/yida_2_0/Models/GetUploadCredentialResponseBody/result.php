<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vyida_2_0\Models\GetUploadCredentialResponseBody;

use AlibabaCloud\Tea\Model;

class result extends Model
{
    /**
     * @example LTAI5tXXXXXXXXXXXXXX
     *
     * @var string
     */
    public $accessid;

    /**
     * @example APP_HXXXXXXXXXXXXX
     *
     * @var string
     */
    public $appType;

    /**
     * @example 1763870000
     *
     * @var string
     */
    public $expire;

    /**
     * @example 合同附件.pdf
     *
     * @var string
     */
    public $fileName;

    /**
     * @example n
     *
     * @var string
     */
    public $headerEnabled;

    /**
     * @var mixed[]
     */
    public $headers;

    /**
     * @example https://dingding-yida-demo.oss-cn-zhangjiakou.aliyuncs.com
     *
     * @var string
     */
    public $host;

    /**
     * @example APP_HXXXXXXXXXXXXX_3f2a9c1e7b4d4e8f9a0b1c2d3e4f5a6b.pdf
     *
     * @var string
     */
    public $objectName;

    /**
     * @example ALIYUN
     *
     * @var string
     */
    public $ossType;

    /**
     * @example eyJleHBpcmF0aW9uIjoiMjAyNi0xMS0yM1QxMjozMDowMC4wMDBaIi...
     *
     * @var string
     */
    public $policy;

    /**
     * @var bool
     */
    public $privateNetwork;

    /**
     * @example Xk9vQ2xXXXXXXXXXXXXXXXXXXXX=
     *
     * @var string
     */
    public $signature;

    /**
     * @example eyJhcHBUeXBlIjoiQVBQX1BCS1QwTUZCRUJURE84VDdTTFZQIi4uLn0.c2lnbmF0dXJl
     *
     * @var string
     */
    public $uploadToken;
    protected $_name = [
        'accessid' => 'accessid',
        'appType' => 'appType',
        'expire' => 'expire',
        'fileName' => 'fileName',
        'headerEnabled' => 'headerEnabled',
        'headers' => 'headers',
        'host' => 'host',
        'objectName' => 'objectName',
        'ossType' => 'ossType',
        'policy' => 'policy',
        'privateNetwork' => 'privateNetwork',
        'signature' => 'signature',
        'uploadToken' => 'uploadToken',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->accessid) {
            $res['accessid'] = $this->accessid;
        }
        if (null !== $this->appType) {
            $res['appType'] = $this->appType;
        }
        if (null !== $this->expire) {
            $res['expire'] = $this->expire;
        }
        if (null !== $this->fileName) {
            $res['fileName'] = $this->fileName;
        }
        if (null !== $this->headerEnabled) {
            $res['headerEnabled'] = $this->headerEnabled;
        }
        if (null !== $this->headers) {
            $res['headers'] = $this->headers;
        }
        if (null !== $this->host) {
            $res['host'] = $this->host;
        }
        if (null !== $this->objectName) {
            $res['objectName'] = $this->objectName;
        }
        if (null !== $this->ossType) {
            $res['ossType'] = $this->ossType;
        }
        if (null !== $this->policy) {
            $res['policy'] = $this->policy;
        }
        if (null !== $this->privateNetwork) {
            $res['privateNetwork'] = $this->privateNetwork;
        }
        if (null !== $this->signature) {
            $res['signature'] = $this->signature;
        }
        if (null !== $this->uploadToken) {
            $res['uploadToken'] = $this->uploadToken;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return result
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['accessid'])) {
            $model->accessid = $map['accessid'];
        }
        if (isset($map['appType'])) {
            $model->appType = $map['appType'];
        }
        if (isset($map['expire'])) {
            $model->expire = $map['expire'];
        }
        if (isset($map['fileName'])) {
            $model->fileName = $map['fileName'];
        }
        if (isset($map['headerEnabled'])) {
            $model->headerEnabled = $map['headerEnabled'];
        }
        if (isset($map['headers'])) {
            $model->headers = $map['headers'];
        }
        if (isset($map['host'])) {
            $model->host = $map['host'];
        }
        if (isset($map['objectName'])) {
            $model->objectName = $map['objectName'];
        }
        if (isset($map['ossType'])) {
            $model->ossType = $map['ossType'];
        }
        if (isset($map['policy'])) {
            $model->policy = $map['policy'];
        }
        if (isset($map['privateNetwork'])) {
            $model->privateNetwork = $map['privateNetwork'];
        }
        if (isset($map['signature'])) {
            $model->signature = $map['signature'];
        }
        if (isset($map['uploadToken'])) {
            $model->uploadToken = $map['uploadToken'];
        }

        return $model;
    }
}
