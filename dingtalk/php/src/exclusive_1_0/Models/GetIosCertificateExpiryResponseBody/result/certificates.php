<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vexclusive_1_0\Models\GetIosCertificateExpiryResponseBody\result;

use AlibabaCloud\Tea\Model;

class certificates extends Model
{
    /**
     * @var string
     */
    public $certificateKey;

    /**
     * @var int
     */
    public $expiresAtMillis;
    protected $_name = [
        'certificateKey' => 'certificateKey',
        'expiresAtMillis' => 'expiresAtMillis',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->certificateKey) {
            $res['certificateKey'] = $this->certificateKey;
        }
        if (null !== $this->expiresAtMillis) {
            $res['expiresAtMillis'] = $this->expiresAtMillis;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return certificates
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['certificateKey'])) {
            $model->certificateKey = $map['certificateKey'];
        }
        if (isset($map['expiresAtMillis'])) {
            $model->expiresAtMillis = $map['expiresAtMillis'];
        }

        return $model;
    }
}
