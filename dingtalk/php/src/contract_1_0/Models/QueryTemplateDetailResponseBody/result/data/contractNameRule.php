<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryTemplateDetailResponseBody\result\data;

use AlibabaCloud\Tea\Model;

class contractNameRule extends Model
{
    /**
     * @description 可选规则说明；当前实现不返回内部表达式，该字段通常为空。
     *
     * @var string
     */
    public $pattern;

    /**
     * @description SPECIFIED_AT_USE / PRESET_PATTERN。
     *
     * @var string
     */
    public $type;
    protected $_name = [
        'pattern' => 'pattern',
        'type' => 'type',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->pattern) {
            $res['pattern'] = $this->pattern;
        }
        if (null !== $this->type) {
            $res['type'] = $this->type;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return contractNameRule
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['pattern'])) {
            $model->pattern = $map['pattern'];
        }
        if (isset($map['type'])) {
            $model->type = $map['type'];
        }

        return $model;
    }
}
