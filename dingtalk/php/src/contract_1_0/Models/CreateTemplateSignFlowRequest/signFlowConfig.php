<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateTemplateSignFlowRequest;

use AlibabaCloud\Tea\Model;

class signFlowConfig extends Model
{
    /**
     * @description 兼容字段，本接口忽略；填写任务全部完成或跳过后异步启动签署。
     *
     * @var bool
     */
    public $autoStart;

    /**
     * @description 兼容字段，本接口忽略；签署顺序继承模板配置。
     *
     * @var bool
     */
    public $isOrderedSign;

    /**
     * @description 仅当模板名称规则为 SPECIFIED_AT_USE 时必填，最多 512 字符；PRESET_PATTERN 时忽略该字段。
     *
     * @var string
     */
    public $signFlowName;
    protected $_name = [
        'autoStart' => 'autoStart',
        'isOrderedSign' => 'isOrderedSign',
        'signFlowName' => 'signFlowName',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->autoStart) {
            $res['autoStart'] = $this->autoStart;
        }
        if (null !== $this->isOrderedSign) {
            $res['isOrderedSign'] = $this->isOrderedSign;
        }
        if (null !== $this->signFlowName) {
            $res['signFlowName'] = $this->signFlowName;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return signFlowConfig
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['autoStart'])) {
            $model->autoStart = $map['autoStart'];
        }
        if (isset($map['isOrderedSign'])) {
            $model->isOrderedSign = $map['isOrderedSign'];
        }
        if (isset($map['signFlowName'])) {
            $model->signFlowName = $map['signFlowName'];
        }

        return $model;
    }
}
