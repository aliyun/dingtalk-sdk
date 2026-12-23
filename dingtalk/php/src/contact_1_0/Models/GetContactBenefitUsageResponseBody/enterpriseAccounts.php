<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\GetContactBenefitUsageResponseBody;

use AlibabaCloud\Tea\Model;

class enterpriseAccounts extends Model
{
    /**
     * @var int
     */
    public $limit;

    /**
     * @var int
     */
    public $used;
    protected $_name = [
        'limit' => 'limit',
        'used' => 'used',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->limit) {
            $res['limit'] = $this->limit;
        }
        if (null !== $this->used) {
            $res['used'] = $this->used;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return enterpriseAccounts
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['limit'])) {
            $model->limit = $map['limit'];
        }
        if (isset($map['used'])) {
            $model->used = $map['used'];
        }

        return $model;
    }
}
