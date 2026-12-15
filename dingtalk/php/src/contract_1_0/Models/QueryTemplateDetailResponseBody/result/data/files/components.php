<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryTemplateDetailResponseBody\result\data\files;

use AlibabaCloud\Tea\Model;

class components extends Model
{
    /**
     * @description 模板控件 ID。
     *
     * @var string
     */
    public $componentId;

    /**
     * @description 控件名称。
     *
     * @var string
     */
    public $componentName;

    /**
     * @description 模板实际控件类型。
     *
     * @var string
     */
    public $componentType;

    /**
     * @description 模板默认值。
     *
     * @var string
     */
    public $defaultValue;

    /**
     * @description 负责该控件的填写方。
     *
     * @var string
     */
    public $fillerId;

    /**
     * @description 是否必填。
     *
     * @var bool
     */
    public $required;
    protected $_name = [
        'componentId' => 'componentId',
        'componentName' => 'componentName',
        'componentType' => 'componentType',
        'defaultValue' => 'defaultValue',
        'fillerId' => 'fillerId',
        'required' => 'required',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->componentId) {
            $res['componentId'] = $this->componentId;
        }
        if (null !== $this->componentName) {
            $res['componentName'] = $this->componentName;
        }
        if (null !== $this->componentType) {
            $res['componentType'] = $this->componentType;
        }
        if (null !== $this->defaultValue) {
            $res['defaultValue'] = $this->defaultValue;
        }
        if (null !== $this->fillerId) {
            $res['fillerId'] = $this->fillerId;
        }
        if (null !== $this->required) {
            $res['required'] = $this->required;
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
        if (isset($map['componentName'])) {
            $model->componentName = $map['componentName'];
        }
        if (isset($map['componentType'])) {
            $model->componentType = $map['componentType'];
        }
        if (isset($map['defaultValue'])) {
            $model->defaultValue = $map['defaultValue'];
        }
        if (isset($map['fillerId'])) {
            $model->fillerId = $map['fillerId'];
        }
        if (isset($map['required'])) {
            $model->required = $map['required'];
        }

        return $model;
    }
}
