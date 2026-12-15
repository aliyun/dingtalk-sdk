<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateUserCustomFieldsRequest;

use AlibabaCloud\SDK\Dingtalk\Vcontact_1_0\Models\UpdateUserCustomFieldsRequest\extAttrs\value;
use AlibabaCloud\Tea\Model;

class extAttrs extends Model
{
    /**
     * @description This parameter is required.
     *
     * @var string
     */
    public $code;

    /**
     * @description This parameter is required.
     *
     * @var value
     */
    public $value;
    protected $_name = [
        'code' => 'code',
        'value' => 'value',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->code) {
            $res['code'] = $this->code;
        }
        if (null !== $this->value) {
            $res['value'] = null !== $this->value ? $this->value->toMap() : null;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return extAttrs
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['code'])) {
            $model->code = $map['code'];
        }
        if (isset($map['value'])) {
            $model->value = value::fromMap($map['value']);
        }

        return $model;
    }
}
