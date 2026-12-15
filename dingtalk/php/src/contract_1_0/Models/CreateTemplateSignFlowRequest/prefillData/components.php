<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateTemplateSignFlowRequest\prefillData;

use AlibabaCloud\Tea\Model;

class components extends Model
{
    /**
     * @description 当前发布版本的控件 ID。
     *
     * @var string
     */
    public $componentId;

    /**
     * @description 本注册 schema 统一使用字符串：TEXT/IMAGE 传字符串，NUMBER 传十进制字符串（如 123.45），DATE 传 yyyy-MM-dd；禁止 null、对象和数组。后端 Object 字段同时支持 NUMBER 的 JSON 数字，若需在网关保留该形式，应先确认注册平台的联合类型配置。
     *
     * @var string
     */
    public $value;
    protected $_name = [
        'componentId' => 'componentId',
        'value' => 'value',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->componentId) {
            $res['componentId'] = $this->componentId;
        }
        if (null !== $this->value) {
            $res['value'] = $this->value;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return components
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['componentId'])) {
            $model->componentId = $map['componentId'];
        }
        if (isset($map['value'])) {
            $model->value = $map['value'];
        }

        return $model;
    }
}
