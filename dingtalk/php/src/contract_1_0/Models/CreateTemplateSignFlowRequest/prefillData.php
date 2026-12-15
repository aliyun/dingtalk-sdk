<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateTemplateSignFlowRequest;

use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\CreateTemplateSignFlowRequest\prefillData\components;
use AlibabaCloud\Tea\Model;

class prefillData extends Model
{
    /**
     * @description 普通控件预填值。
     *
     * @var components[]
     */
    public $components;

    /**
     * @description 当前发布版本引用的文件模板 ID。
     *
     * @var string
     */
    public $fileTemplateId;
    protected $_name = [
        'components' => 'components',
        'fileTemplateId' => 'fileTemplateId',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->components) {
            $res['components'] = [];
            if (null !== $this->components && \is_array($this->components)) {
                $n = 0;
                foreach ($this->components as $item) {
                    $res['components'][$n++] = null !== $item ? $item->toMap() : $item;
                }
            }
        }
        if (null !== $this->fileTemplateId) {
            $res['fileTemplateId'] = $this->fileTemplateId;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return prefillData
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['components'])) {
            if (!empty($map['components'])) {
                $model->components = [];
                $n = 0;
                foreach ($map['components'] as $item) {
                    $model->components[$n++] = null !== $item ? components::fromMap($item) : $item;
                }
            }
        }
        if (isset($map['fileTemplateId'])) {
            $model->fileTemplateId = $map['fileTemplateId'];
        }

        return $model;
    }
}
