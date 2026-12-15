<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryTemplateDetailResponseBody\result\data;

use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryTemplateDetailResponseBody\result\data\files\components;
use AlibabaCloud\Tea\Model;

class files extends Model
{
    /**
     * @description 可通过接口预填的普通控件。
     *
     * @var components[]
     */
    public $components;

    /**
     * @description 不含扩展名的文件名称。
     *
     * @var string
     */
    public $fileName;

    /**
     * @description 文件模板 ID。
     *
     * @var string
     */
    public $fileTemplateId;
    protected $_name = [
        'components' => 'components',
        'fileName' => 'fileName',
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
        if (null !== $this->fileName) {
            $res['fileName'] = $this->fileName;
        }
        if (null !== $this->fileTemplateId) {
            $res['fileTemplateId'] = $this->fileTemplateId;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return files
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
        if (isset($map['fileName'])) {
            $model->fileName = $map['fileName'];
        }
        if (isset($map['fileTemplateId'])) {
            $model->fileTemplateId = $map['fileTemplateId'];
        }

        return $model;
    }
}
